"""Build the static site for every UE that has a ue.yaml with a ``site`` section.

Usage (from anywhere): python3 -I build.py [--inclure-non-publiees] [--sortie DOSSIER]
  --inclure-non-publiees  build also the UE whose ue.yaml has ``site.publier: false``
                          (rendering check before publication; the real ue.yaml is not changed)
  --sortie DOSSIER        write content/ and docs/ under DOSSIER instead of this folder
                          (to try a build without touching the published docs/)
For each UE: copies the Markdown of its exercises and complete subjects into
content/<ue>/, converts it with pandoc and writes docs/ (served by GitHub Pages).
docs/index.html is the hub of the seven UE; each UE has docs/ueN/index.html.
The UE 4 pages keep their historical URLs (docs/exercices/, docs/sujets/).
Vocabulary by ``epreuve.nature``: written UE (ecrit) list « dossiers à la pièce » ; the oral
(UE 6) lists « Sujet d'oral n° N » and the dissertation (UE 7) « Exercice méthodologique n° N »,
numbered in the order of ``site.exercices`` (or by their ``numero`` key), without dossier grouping.
"""
from __future__ import annotations

import argparse
import html
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CONTENT = HERE / "content"
DOCS = HERE / "docs"
sys.path.insert(0, str(ROOT / "outils"))  # dscgcheck, et PyYAML déposé à côté sur le VPS
import yaml  # noqa: E402
from dscgcheck.config import UEConfig, all_ues  # noqa: E402

FONTS = ("https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;"
         "0,8..60,600;0,8..60,700;1,8..60,400;1,8..60,600&display=swap")
ICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
        "%3Crect width='32' height='32' fill='%23fbfbf9'/%3E%3Cpath d='M8 0v32' stroke='%23c8475d' "
        "stroke-width='2'/%3E%3Cpath d='M0 11h32M0 19h32M0 27h32' stroke='%23a9c4e0'/%3E%3C/svg%3E")
BASE_URL = "https://stephanefullstack.github.io/dscglab/"
# Mesure d'audience Umami, sans cookie ; data-domains : les essais en local ne comptent pas.
UMAMI = ('<script defer src="https://analytics.digitslane.com/script.js" '
         'data-website-id="68e8e7f6-691b-4430-bf7c-74b5f1236732" data-domains="stephanefullstack.github.io" '
         'data-do-not-track="true"></script>')
FOOTER = ("Supports d'entraînement non officiels, sans lien avec le ministère ni avec les organisateurs "
          "de l'examen. Réglementation applicable au {date}. Les corrigés ont été contrôlés par un outil "
          "de vérification automatique ; ils peuvent néanmoins comporter des erreurs. "
          "La fréquentation du site est mesurée sans cookie.")
IGNORE_RE = re.compile(r"\s*<!-- (?:ue4check|dscgcheck):ignorer -->")
# Fichiers du dossier de travail cités entre accents graves (`regles/x.yaml`, `fiches/F01.md`…).
INTERNE_RE = re.compile(r"`[^`\n]*\.(?:yaml|md|py)`|`(?:ue\d/)?(?:fiches|regles|gabarits|outils)/[^`\n]*`")
LIGNE_RE = re.compile(r"^L(\d{1,3}) ")
PARA_RE = re.compile(r"<p>([^<]*(?:<(?!/p>)[^<]*)*)</p>")   # boucle déroulée : temps linéaire

# Épreuves sans « dossiers » : vocabulaire propre (epreuve.nature de ue.yaml).
VOCABULAIRE = {
    "oral": {"unite": "Sujet d'oral", "rubrique": "Sujets d'oral",
             "pluriel": ("sujet d'oral", "sujets d'oral"), "note": "Grille indicative sur {pts}"},
    "memoire": {"unite": "Exercice méthodologique", "rubrique": "Exercices méthodologiques",
                "pluriel": ("exercice méthodologique", "exercices méthodologiques"),
                "note": "Auto-évaluation sur {pts}"},
}


def esc(s) -> str:
    """HTML-escape prose: apostrophes are left as they are (attributes are double-quoted)."""
    return html.escape(str(s), quote=False)


def fr_date(iso: str) -> str:
    mois = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre",
            "octobre", "novembre", "décembre"]
    y, m, d = str(iso).split("-")
    return f"{int(d)}{'er' if int(d) == 1 else ''} {mois[int(m) - 1]} {y}"


def rel(page_dir: str, target: str) -> str:
    """Relative href from the directory of a page to a target, both relative to docs/."""
    return os.path.relpath(target, page_dir or ".").replace(os.sep, "/")


def pandoc(md: str) -> str:
    return subprocess.run(["pandoc", "-f", "gfm", "-t", "html5", "--wrap=none"],
                          input=md, capture_output=True, text=True, check=True).stdout


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


# --- per-UE paths and metadata -------------------------------------------------

def ue_dir(cfg: UEConfig) -> str:
    return f"ue{cfg.numero}"


def pages_root(cfg: UEConfig) -> str:
    return str(cfg.get("site.racine_pages", "") or "")


def pair_dir(cfg: UEConfig, kind: str, item_id: str) -> str:
    return f"{pages_root(cfg)}{kind}/{item_id}"


def vocab(cfg: UEConfig) -> dict | None:
    """Vocabulary of an oral or dissertation UE, None for a written one (dossiers)."""
    return VOCABULAIRE.get(str((cfg.data.get("epreuve") or {}).get("nature", "ecrit")))


def numero(cfg: UEConfig, item: dict) -> int:
    if item.get("numero") is not None:
        return int(item["numero"])
    return [e["id"] for e in cfg.get("site.exercices") or []].index(item["id"]) + 1


def titre_numerote(cfg: UEConfig, item: dict, titre: str) -> str:
    """« Sujet d'oral n° 1 : titre », sans doubler le préfixe s'il est déjà dans le titre."""
    prefixe = f"{vocab(cfg)['unite']} n° {numero(cfg, item)}"
    return titre if titre.startswith(prefixe) else f"{prefixe} : {titre}"


def duree_oral(ep: dict) -> str:
    prep = int(ep.get("preparation_minutes", 0))
    prep_txt = f"{prep // 60} h" if prep % 60 == 0 else f"{prep} min"
    return (f"{prep_txt} de préparation, puis {ep.get('expose_minutes')} min d'exposé "
            f"et {ep.get('entretien_minutes')} min d'entretien")


def exercise_meta(cfg: UEConfig, item: dict) -> tuple[dict, float, str]:
    """(dossier of ue.yaml, points, duration) of an exercise."""
    dossier = cfg.bareme.dossier(int(item["dossier"])) or {"titre": f"Dossier {item['dossier']}"}
    pts = dossier.get("points")
    if pts is None:
        data = yaml.safe_load((cfg.root / "exercices" / item["source"] / "corrige.yaml")
                              .read_text(encoding="utf-8"))
        pts = sum(float(q["points"]) for q in data["bareme"]["dossiers"][0]["questions"])
    # Barème libre : l'exercice donne son propre titre et sa durée (site.exercices).
    dossier = {**dossier, **{k: item[k] for k in ("titre", "duree") if item.get(k)}}
    if vocab(cfg) and cfg.data["epreuve"].get("nature") == "oral" and not item.get("duree"):
        dossier["duree"] = duree_oral(cfg.data["epreuve"])
    return dossier, float(pts), str(dossier.get("duree", ""))


def fmt_pts(x: float) -> str:
    return f"{x:g}".replace(".", ",")


# --- markdown cleaning ----------------------------------------------------------

def clean(md: str, cfg: UEConfig, page_dir: str) -> str:
    """Strip the title lines and the working-folder references; link the exercise paths."""
    lines = md.split("\n")
    if lines and lines[0].startswith("# "):
        lines = lines[1:]
        while lines and not lines[0].strip():
            lines = lines[1:]
        if lines and lines[0].startswith("## "):
            lines = lines[1:]
    md = "\n".join(lines)
    for rule in cfg.get("site.nettoyage") or []:
        md = re.sub(rule["motif"], rule.get("remplacement", ""), md)
    md = IGNORE_RE.sub("", md)
    by_source = {e["source"]: e for e in cfg.get("site.exercices") or []}

    def link(m: re.Match) -> str:
        e = by_source.get(m.group(1))
        if not e:
            return m.group(0)
        return f"[{e['cas']}]({rel(page_dir, pair_dir(cfg, 'exercices', e['id']) + '/sujet.html')})"

    md = re.sub(r"`exercices/([a-z0-9_]+)`", link, md)
    left = [w for w in ("corrige.yaml", "ue4check", "dscgcheck", "gabarits/") if w in md]
    if left:
        print(f"ATTENTION, références internes restantes (UE {cfg.numero}) :", left, file=sys.stderr)
    cites = sorted(set(INTERNE_RE.findall(md)))
    if cites:
        print(f"À VÉRIFIER, fichiers de travail cités (UE {cfg.numero}, {page_dir}) :", cites, file=sys.stderr)
    return md


def lignes_numerotees(body: str) -> str:
    """Paragraphs made of hard-broken lines with « L05 » markers: one block per line, number in margin."""
    def para(m: re.Match) -> str:
        if "<br />\n" not in m.group(1):
            return m.group(0)
        lines = m.group(1).split("<br />\n")
        if not any(LIGNE_RE.match(li) for li in lines):
            return m.group(0)
        out = []
        for li in lines:
            n = LIGNE_RE.match(li)
            num = f'<span class="num">{int(n.group(1))}</span> ' if n else ""
            out.append(f'<span class="ligne">{num}{li[n.end():] if n else li}</span>')
        return '<p class="lignes-numerotees">' + "\n".join(out) + "</p>"
    return PARA_RE.sub(para, body)


# --- référencement ----------------------------------------------------------------

def abrege(s: str, limite: int) -> str:
    """Coupe au dernier mot entier avant la limite."""
    s = re.sub(r"\s+", " ", s).strip()
    if len(s) <= limite:
        return s
    return s[:limite - 1].rsplit(" ", 1)[0].rstrip(" ,;:(«") + "…"


def cas_court(cas: str) -> str:
    """« SAS X : cautionnement, gage » donne « SAS X »."""
    return re.split(r"\s*:\s|\s*\(|, ", cas, maxsplit=1)[0].strip()


def titre_page(titre: str, cas: str) -> str:
    """Titre court : thème puis cas ; un thème bref laisse la place au détail du cas."""
    if len(titre) <= 40:
        return f"{titre}, {abrege(cas, 85)}"
    return f"{abrege(titre, 85)}, {abrege(cas_court(cas), 45)}"


def url_publique(chemin: str) -> str:
    return BASE_URL + quote(re.sub(r"(^|/)index\.html$", r"\1", chemin))


def write_sitemap() -> int:
    urls = sorted(url_publique(p.relative_to(DOCS).as_posix()) for p in DOCS.rglob("*.html"))
    (DOCS / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{html.escape(u)}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    return len(urls)


# --- page skeleton ----------------------------------------------------------------

def page(*, title: str, page_dir: str, margin: str, body: str, kind: str, cfg: UEConfig | None,
         description: str, date: str, nom: str = "index.html") -> str:
    sigle = (f'<a class="sigle" href="{rel(page_dir, "index.html")}"><span>DSCG</span></a>'
             if cfg is None else
             f'<a class="sigle" href="{rel(page_dir, "index.html")}"><span>DSCG</span></a>'
             f'<a class="sigle ue" href="{rel(page_dir, ue_dir(cfg) + "/index.html")}">'
             f'<span>{esc(str(cfg.get("site.sigle", "UE " + str(cfg.numero))))}</span></a>')
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{url_publique(page_dir + "/" + nom if page_dir else nom)}">
<link rel="icon" href="{ICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="{rel(page_dir, "style.css")}">
{UMAMI}
</head>
<body class="{kind}">
<div class="copie">
<aside class="marge">
{sigle}
{margin}
</aside>
<main>
{body}
</main>
</div>
<footer>
<p>{FOOTER.format(date=date)}</p>
</footer>
</body>
</html>
"""


def margin_block(items: list[str], links: list[tuple[str, str]], current: str = "") -> str:
    out = "".join(f"<p>{esc(i)}</p>" for i in items)
    if links:
        out += "<nav>" + "".join(
            f'<a href="{href}"{" aria-current=" + chr(34) + "page" + chr(34) if href == current else ""}>'
            f'{esc(label)}</a>' for label, href in links) + "</nav>"
    return out


# --- builders -------------------------------------------------------------------

def build_pair(cfg: UEConfig, kind: str, item: dict, head: str, items: list[str], title: str,
               themes: str) -> None:
    """A sujet/corrigé pair: exercise or complete subject. ``themes`` feeds the meta descriptions."""
    src = cfg.root / kind / item["source"]
    dst = CONTENT / ue_dir(cfg) / item["id"]
    dst.mkdir(parents=True, exist_ok=True)
    for name in ("sujet.md", "corrige.md"):
        shutil.copy(src / name, dst / name)
    page_dir = pair_dir(cfg, kind, item["id"])
    links = [("Sujet", "sujet.html"), ("Corrigé", "corrige.html")]
    date = fr_date(cfg.data["date_reglementaire"])
    ue = f"DSCG UE {cfg.numero}"
    sujet_md = clean((dst / "sujet.md").read_text(encoding="utf-8"), cfg, page_dir)
    corr_md = clean((dst / "corrige.md").read_text(encoding="utf-8"), cfg, page_dir)
    write(DOCS / page_dir / "sujet.html", page(
        title=f"{ue} : {title}", page_dir=page_dir, kind="sujet", cfg=cfg, date=date, nom="sujet.html",
        description=abrege(f"Sujet d'entraînement {ue}, session 2027, avec corrigé et barème. {themes}", 300),
        margin=margin_block(items, links, "sujet.html"),
        body=head + lignes_numerotees(pandoc(sujet_md))
        + '<p class="vers-corrige">Quand vous avez terminé : <a href="corrige.html">ouvrir le corrigé</a>.</p>'))
    avant = str(cfg.get("site.textes.avant_corrige", "Corrigé indicatif et barème."))
    write(DOCS / page_dir / "corrige.html", page(
        title=f"Corrigé {ue} : {title}", page_dir=page_dir, kind="corrige", cfg=cfg, date=date, nom="corrige.html",
        description=abrege(f"Corrigé détaillé et barème, {ue}, session 2027. {themes}", 300),
        margin=margin_block(items, links, "corrige.html"),
        body=head + f'<p class="avant">{esc(avant)}</p>' + lignes_numerotees(pandoc(corr_md))))


def build_exercise(cfg: UEConfig, item: dict) -> None:
    dossier, pts, dur = exercise_meta(cfg, item)
    v = vocab(cfg)
    if v:
        titre = titre_numerote(cfg, item, dossier["titre"])
        items = [f"{v['unite']} n° {numero(cfg, item)}", v["note"].format(pts=fmt_pts(pts))] + ([dur] if dur else [])
        head = f"<h1>{esc(titre)}</h1><p class=\"cas\">{esc(item['cas'])}</p>"
        build_pair(cfg, "exercices", item, head, items, abrege(titre, 110),
                   f"{titre}. {item['cas']}")
        return
    items = [f"Dossier {item['dossier']}", f"{fmt_pts(pts)} points"] + ([dur] if dur else [])
    head = f"<h1>{esc(dossier['titre'])}</h1><p class=\"cas\">{esc(item['cas'])}</p>"
    build_pair(cfg, "exercices", item, head, items, titre_page(dossier["titre"], item["cas"]),
               f"{dossier['titre']} : {item['cas']}")


def build_subject(cfg: UEConfig, item: dict) -> None:
    by_id = {e["id"]: e for e in cfg.get("site.exercices") or []}
    comp = " ; ".join(f"dossier {by_id[p]['dossier']}, {by_id[p]['cas']}" for p in item["composition"])
    ep = cfg.data["epreuve"]
    items = ["Sujet complet", f"{ep['duree_heures']} heures", f"{fmt_pts(cfg.bareme.total)} points"]
    head = f"<h1>Sujet d'entraînement n° {item['numero']}</h1><p class=\"cas\">{esc(comp)}.</p>"
    noms = list(dict.fromkeys(cas_court(by_id[p]["cas"]) for p in item["composition"]))
    themes = " ; ".join(f"{exercise_meta(cfg, by_id[p])[0]['titre']} ({cas_court(by_id[p]['cas'])})"
                        for p in item["composition"])
    build_pair(cfg, "sujets", item, head, items,
               f"sujet complet n° {item['numero']}, {abrege(', '.join(noms), 70)}",
               f"Sujet complet n° {item['numero']} : {themes}")


def build_ue_index(cfg: UEConfig) -> None:
    t = cfg.get("site.textes") or {}
    page_dir = ue_dir(cfg)
    exercises = cfg.get("site.exercices") or []
    subjects = cfg.get("site.sujets") or []
    by_id = {e["id"]: e for e in exercises}
    dossiers = sorted(cfg.bareme.dossiers, key=lambda d: int(d["numero"]))

    def links(kind: str, item_id: str) -> str:
        base = pair_dir(cfg, kind, item_id)
        return (f'<a href="{rel(page_dir, base + "/sujet.html")}">Sujet</a> '
                f'<a href="{rel(page_dir, base + "/corrige.html")}">Corrigé</a>')

    body = f"""
<h1>{t.get("titre", cfg.data["intitule"])}</h1>
<p class="chapeau">{esc(str(t.get("chapeau", "")))}</p>
"""
    if subjects:
        # Barème libre : un sujet peut n'utiliser que les premiers dossiers de la configuration.
        cols = dossiers[:max(len(s["composition"]) for s in subjects)]
        heads = "".join(
            (f'<th>Dossier {d["numero"]}<br><span>{esc(d.get("titre_court", d["titre"]))}'
             f'{", " + fmt_pts(float(d["points"])) + " points" if d.get("points") is not None else ""}</span></th>'
             if d.get("points") is not None or d["titre"] != f"Dossier {d['numero']}"
             else f'<th>Dossier {d["numero"]}</th>')
            for d in cols)
        rows = "".join(
            f'<tr><th scope="row">N° {s["numero"]}</th>'
            + "".join(f"<td>{esc(by_id[p]['cas'])}</td>" for p in s["composition"])
            + f'<td class="liens">{links("sujets", s["id"])}</td></tr>' for s in subjects)
        body += f"""
<h2>{esc(str(t.get("titre_sujets", "Sujets complets")))}</h2>
<p>{esc(str(t.get("presentation", "")))}</p>
<table class="sujets">
<thead><tr><th></th>{heads}<th></th></tr></thead>
<tbody>{rows}</tbody></table>
"""
        if t.get("note_sujets"):
            body += f'<p class="note">{esc(str(t["note_sujets"]))}</p>\n'
    v = vocab(cfg)
    if exercises and v:
        lis = ""
        for e in sorted(exercises, key=lambda e: numero(cfg, e)):
            dossier, pts, dur = exercise_meta(cfg, e)
            meta = v["note"].format(pts=fmt_pts(pts)) + (f" ; {dur}" if dur else "")
            lis += (f'<li><span class="cas"><strong>{esc(titre_numerote(cfg, e, dossier["titre"]))}</strong>'
                    f'<span class="sous-titre">{esc(e["cas"])}</span>'
                    f'<span class="meta">{esc(meta)}</span></span>'
                    f'<span class="liens">{links("exercices", e["id"])}</span></li>')
        body += f"""
<h2>{esc(str(t.get("titre_dossiers", v["rubrique"])))}</h2>
<p>{esc(str(t.get("intro_dossiers", "")))}</p>
<ul class="dossiers numerotes">{lis}</ul>"""
    elif exercises:
        body += f"""
<h2>{esc(str(t.get("titre_dossiers", "Dossiers à la pièce")))}</h2>
<p>{esc(str(t.get("intro_dossiers", "")))}</p>
"""
        for d in dossiers:
            es = [e for e in exercises if int(e["dossier"]) == int(d["numero"])]
            if not es:
                continue
            lis = ""
            for e in es:
                _, pts, dur = exercise_meta(cfg, e)
                meta = f"{fmt_pts(pts)} points" + (f", {dur}" if dur else "")
                lis += (f'<li><span class="cas">{esc(e["cas"])}</span>'
                        f'<span class="meta">{esc(meta)}</span>'
                        f'<span class="liens">{links("exercices", e["id"])}</span></li>')
            name = f"Dossier {d['numero']}"
            if d["titre"] != name:
                name += f" : {d['titre']}"
            body += f'<h3>{esc(name)}</h3><ul class="dossiers">{lis}</ul>'
    if t.get("methode"):
        body += "\n<h2>Comment s'entraîner</h2>\n<ol class=\"methode\">\n" + "".join(
            f"<li>{esc(str(m))}</li>\n" for m in t["methode"]) + "</ol>\n"
    if t.get("ce_que_vous_lisez"):
        body += f"\n<h2>Ce que vous lisez</h2>\n<p>{esc(str(t['ce_que_vous_lisez']))}</p>\n"
    write(DOCS / page_dir / "index.html", page(
        title=f"DSCG UE {cfg.numero}, {cfg.data['intitule']} : sujets et corrigés, session 2027", page_dir=page_dir, kind="accueil", cfg=cfg,
        description=str(cfg.get("site.description_meta", "")), date=fr_date(cfg.data["date_reglementaire"]),
        margin=margin_block(["Entraînement", "session 2027"], []), body=body))


def build_hub(configs: dict[int, UEConfig]) -> None:
    registry = yaml.safe_load((ROOT / "commun" / "ues.yaml").read_text(encoding="utf-8"))["ues"]
    rows = ""
    for ue in registry:
        n = int(ue["numero"])
        cfg = configs.get(n)
        if cfg is not None and cfg.get("site.publier", False):
            n_ex = len(cfg.get("site.exercices") or [])
            n_su = len(cfg.get("site.sujets") or [])
            what = []
            v = vocab(cfg)
            if v and n_ex:
                what.append(f"{n_ex} {v['pluriel'][n_ex > 1]}")
                n_ex = 0
            if n_su:
                what.append(f"{n_su} sujet{'s' if n_su > 1 else ''} complet{'s' if n_su > 1 else ''}")
            if n_ex:
                what.append(f"{n_ex} dossier{'s' if n_ex > 1 else ''} à la pièce")
            status = f'<a href="{ue_dir(cfg)}/index.html">{esc(", ".join(what) or "Ouvrir")}</a>'
            klass = ""
        else:
            status = "En préparation"
            klass = ' class="attente"'
        rows += (f'<li{klass}><span class="num">UE {n}</span><span class="cas">{esc(ue["intitule"])}</span>'
                 f'<span class="meta">{esc(ue["format"])}</span><span class="liens">{status}</span></li>')
    body = f"""
<h1>DSCG<br>s'entraîner pour la session 2027</h1>
<p class="chapeau">Des sujets au format de chaque épreuve, avec leur corrigé et leur barème, construits sur le programme de l'arrêté du 4 août 2025 et sur la réglementation en vigueur au 31 décembre 2026. Une unité d'enseignement à la fois : les autres arrivent.</p>
<h2>Les sept unités d'enseignement</h2>
<ul class="dossiers hub">{rows}</ul>
<h2>Comment s'entraîner</h2>
<ol class="methode">
<li>Choisissez une épreuve, puis un sujet complet ou un dossier seul.</li>
<li>Composez dans le temps indiqué, dans les conditions de l'examen : les corrigés sont sur une page séparée.</li>
<li>Notez-vous avec le barème, item par item, puis relisez les erreurs fréquentes relevées par les jurys.</li>
</ol>
<h2>Ce que vous lisez</h2>
<p>Les cas sont originaux. Les corrigés citent les textes applicables et signalent par la mention [V] les règles vérifiées sur le texte officiel ; leurs calculs et leurs barèmes ont été contrôlés par un outil de vérification automatique. Aucun document officiel (sujets d'annales, guide pédagogique, rapports du jury) n'est reproduit ici.</p>
"""
    write(DOCS / "index.html", page(
        title="DSCG 2027 : sujets d'entraînement et corrigés gratuits, UE 1 à UE 7", page_dir="", kind="accueil hub", cfg=None,
        description="Entraînement au DSCG, session 2027 : sujets et corrigés pour les sept unités d'enseignement.",
        date="31 décembre 2026", margin=margin_block(["Entraînement", "session 2027"], []), body=body))


def main(argv: list[str] | None = None) -> None:
    global DOCS, CONTENT
    parser = argparse.ArgumentParser(description="Génère le site statique des sept UE.")
    parser.add_argument("--inclure-non-publiees", action="store_true",
                        help="construire aussi les UE dont site.publier vaut false (essai de rendu)")
    parser.add_argument("--sortie", metavar="DOSSIER",
                        help="écrire content/ et docs/ dans ce dossier plutôt qu'à côté de build.py")
    args = parser.parse_args(argv)
    if args.sortie:
        DOCS = Path(args.sortie).resolve() / "docs"
        CONTENT = Path(args.sortie).resolve() / "content"
        DOCS.parent.mkdir(parents=True, exist_ok=True)
    if DOCS.exists():
        shutil.rmtree(DOCS)
    if CONTENT.exists():
        shutil.rmtree(CONTENT)
    DOCS.mkdir()
    (DOCS / ".nojekyll").write_text("")
    shutil.copy(HERE / "style.css", DOCS / "style.css")
    configs = {cfg.numero: cfg for cfg in all_ues() if cfg.data.get("site")}
    if args.inclure_non_publiees:
        for cfg in configs.values():
            cfg.data["site"]["publier"] = True     # en mémoire seulement : ue.yaml n'est pas modifié
    for cfg in configs.values():
        if not cfg.get("site.publier", False):
            continue
        for item in cfg.get("site.exercices") or []:
            build_exercise(cfg, item)
        for item in cfg.get("site.sujets") or []:
            build_subject(cfg, item)
        build_ue_index(cfg)
    build_hub(configs)
    n = write_sitemap()
    print(f"{n} pages écrites dans {DOCS}")


if __name__ == "__main__":
    main()
