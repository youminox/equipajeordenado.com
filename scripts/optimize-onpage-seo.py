#!/usr/bin/env python3
"""
Programmatic on-page SEO overhaul for equipajeordenado.com.

Applies across all posts in data/posts.json:
1. Removes scraped WordPress YouTube fallback links ("Play on YouTube").
2. Repairs grammar scars left by year-removal regexes and punctuation spacing.
3. Enriches context-free titles in `que-se-puede-llevar-en-el-equipaje-de-mano`
   so every H1 and <title> explicitly targets cabin/hand-luggage intent.
4. Generates concise, non-truncated `seoTitle` (<= 60 chars) and CTR-oriented
   `description` (130-158 chars, complete sentences, no trailing "...") for
   every indexable on-topic post.
5. Injects 3-4 contextual internal links inside the body HTML of every
   non-editorial indexable on-topic post (idempotent via data-internal-links).
"""
import json
import os
import re
from html import unescape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POSTS_PATH = os.path.join(ROOT, "data", "posts.json")
SEO_INDEX_PATH = os.path.join(ROOT, "data", "seo-index.json")
EDITORIAL_DIR = os.path.join(ROOT, "data", "editorial")

SITE_SUFFIX = " | Equipaje Ordenado"
YEAR_RE = re.compile(r"\b(19[5-9]\d|20[0-3]\d)\b")

STOPWORDS = {
    "de", "la", "el", "en", "y", "para", "los", "las", "del", "con", "tu", "tus",
    "que", "a", "al", "un", "una", "por", "como", "guia", "completa", "definitiva",
    "actualizada", "practica", "mejor", "mejores", "equipaje", "mano", "maleta",
    "maletas", "cabina", "carry", "on", "mochila", "mochilas", "viaje", "viajes",
    "viajar", "viajero", "viajeros", "vuelo", "vuelos", "avion", "aviones",
    "aeropuerto", "aerolinea", "aerolineas", "llevar", "puedo", "puede", "pueden",
    "puedes", "se", "es", "son", "cual", "cuales", "tipo", "tipos", "opciones",
    "caracteristicas", "esenciales", "importantes", "recomendadas", "recomendados",
    "top", "modelo", "modelos", "elegir", "buscar", "considerar", "hacer", "si",
    "todo", "sobre", "saber", "necesitas", "debes", "permitido", "permitidos",
    "permitidas", "normas", "reglas",
}

TRAILING_BAD_WORDS = {
    "de", "del", "en", "y", "o", "u", "a", "al", "para", "con", "sin", "por",
    "el", "la", "los", "las", "un", "una", "unos", "unas", "su", "sus", "tu",
    "tus", "que", "si", "se", "es", "son", "como", "más", "mas", "muy", "entre",
    "sobre", "hacia", "desde", "según", "segun", "ante", "bajo", "tras",
}

FLUFF_PREFIX_RE = re.compile(
    r"^(?:Guía\s+(?:Definitiva|Completa|Práctica|Actualizada)\s*:\s*|"
    r"Todo\s+[Ss]obre\s+(?:el\s+|la\s+|los\s+|las\s+)?|"
    r"Lista\s+(?:Completa|Actualizada)\s*:\s*|"
    r"Comparativa\s+Completa\s*:\s*|"
    r"Descubre\s+(?:el\s+|la\s+|los\s+|las\s+|qué\s+|cómo\s+)?|"
    r"Conoce\s+(?:las\s+|los\s+|el\s+|la\s+)?)",
    re.I,
)

FLUFF_SUFFIX_RE = re.compile(
    r"(?:\s*[-|–—:]\s*(?:Guía\s+(?:Completa|Práctica|Actualizada|Definitiva).*|"
    r"Todo\s+lo\s+que\s+(?:Debes|Necesitas)\s+Saber.*|"
    r"Conoce\s+las\s+Reglas.*|"
    r"Lo\s+Que\s+Debes\s+Saber.*|"
    r"Consejos\s+y\s+Recomendaciones.*|"
    r"Medidas\s+y\s+Consejos.*|"
    r"Lista\s+[Cc]ompleta.*|"
    r"¡Descubre.*))$",
    re.I,
)

YOUTUBE_P_RE = re.compile(
    r"<p[^>]*>\s*<a[^>]*href=[\"']https?://(?:www\.)?(?:youtube\.com|youtu\.be)[^\"']*[\"'][^>]*>\s*Play on YouTube\s*</a>\s*</p>",
    re.I,
)
YOUTUBE_A_RE = re.compile(
    r"<a[^>]*href=[\"']https?://(?:www\.)?(?:youtube\.com|youtu\.be)[^\"']*[\"'][^>]*>\s*Play on YouTube\s*</a>",
    re.I,
)

CONTEXT_RE = re.compile(r"equipaje|maleta|mochila|avi[oó]n|cabina|vuelo", re.I)

THROAT_CLEAR_RE = re.compile(
    r"^(?:Cuando planeamos un viaje|Viajar (?:en avión |siempre |se ha |es )|Empacar una maleta|"
    r"En la vida cotidiana|La seguridad en los aeropuertos|La decoración de interiores|"
    r"La legalidad de llevar|La interrogante sobre|La idea de llevar|Preparar el equipaje|"
    r"Al momento de viajar|Planificar un viaje|A la hora de viajar)",
    re.I,
)


def strip_html(html: str) -> str:
    txt = re.sub(r"<[^>]+>", " ", html or "")
    txt = unescape(txt)
    return re.sub(r"\s+", " ", txt).strip()


def clean_text_scars(text: str) -> str:
    if not text:
        return text
    # Fix grammar scars from previous year stripping
    text = re.sub(r"\bpara el [Aa]ño\s*\?", "?", text)
    text = re.sub(r"\ben el [Aa]ño\s*\?", "?", text)
    text = re.sub(r"\bpara el [Aa]ño\b", "en la actualidad", text)
    text = re.sub(r"\ben el [Aa]ño\s*([,.;:])", r"\1", text)
    text = re.sub(r"\bdel [Aa]ño\s+([,.;:])", r"del año\1", text)
    text = re.sub(r"\s+([,.;:?!])", r"\1", text)
    text = re.sub(r" {2,}", " ", text)
    return text.strip()


def clean_html_scars(html: str) -> str:
    if not html:
        return html
    html = YOUTUBE_P_RE.sub("", html)
    html = YOUTUBE_A_RE.sub("", html)
    # Remove any empty paragraphs left behind
    html = re.sub(r"<p[^>]*>\s*</p>", "", html, flags=re.I)
    # Fix scars inside text nodes without breaking HTML tags/attributes
    parts = re.split(r"(<[^>]+>)", html)
    for i in range(0, len(parts), 2):
        seg = parts[i]
        if not seg:
            continue
        seg = re.sub(r"\bpara el [Aa]ño\s*\?", "?", seg)
        seg = re.sub(r"\ben el [Aa]ño\s*\?", "?", seg)
        seg = re.sub(r"\bpara el [Aa]ño\b", "en la actualidad", seg)
        seg = re.sub(r"\s+([,.;:?!])", r"\1", seg)
        seg = re.sub(r" {2,}", " ", seg)
        parts[i] = seg
    return "".join(parts)


def enrich_que_se_puede_llevar_title(title: str) -> str:
    if CONTEXT_RE.search(title):
        return title
    t = FLUFF_SUFFIX_RE.sub("", title).strip()
    t = re.sub(r"^(?:Lista Actualizada|Comparativa Completa|Todo Sobre)\s*:\s*", "", t, flags=re.I).strip()
    t = t.rstrip(" -|:")
    if t.endswith("?"):
        return t[:-1].rstrip() + " en el Equipaje de Mano?"
    return t + " en el Equipaje de Mano"


def build_seo_title(title: str, max_len: int = 60) -> str:
    t = clean_text_scars(title)
    t = FLUFF_SUFFIX_RE.sub("", t).strip()
    t = FLUFF_PREFIX_RE.sub("", t).strip()
    t = re.sub(r"\s*\|\s*$", "", t).strip(" -–—:")
    if t and t[0].islower():
        t = t[0].upper() + t[1:]

    # Ensure balanced Spanish question mark if started with ¿
    def ensure_q(s: str) -> str:
        s = s.rstrip(" ,;:-–—|")
        if s.startswith("¿") and not s.endswith("?"):
            return s + "?"
        return s

    # If the clean title + site suffix fits <= max_len, keep brand suffix
    if len(t) + len(SITE_SUFFIX) <= max_len:
        return f"{t}{SITE_SUFFIX}"
    if len(t) <= max_len:
        return ensure_q(t)

    # Try taking text before colon/pipe/dash if substantial
    for sep in (":", " | ", " - ", " — "):
        if sep in t:
            head = ensure_q(t.split(sep, 1)[0].strip())
            if 22 <= len(head) <= max_len:
                if len(head) + len(SITE_SUFFIX) <= max_len:
                    return f"{head}{SITE_SUFFIX}"
                return head

    # Word-boundary trim cleanly
    limit = max_len - (1 if t.startswith("¿") else 0)
    words = t.split()
    out = []
    cur = 0
    for w in words:
        add = len(w) + (1 if out else 0)
        if cur + add > limit:
            break
        out.append(w)
        cur += add
    while len(out) > 3 and out[-1].rstrip(".,;:?!").lower() in TRAILING_BAD_WORDS:
        out.pop()
    res = ensure_q(" ".join(out))
    if len(res) > max_len:
        res = res[:max_len].rsplit(" ", 1)[0]
        res = ensure_q(res)
    return res


def build_meta_description(post: dict) -> str:
    title_clean = FLUFF_SUFFIX_RE.sub("", FLUFF_PREFIX_RE.sub("", post["title"])).strip(" -–—:")
    title_clean = clean_text_scars(title_clean)
    plain = strip_html(post.get("content", ""))
    plain = YEAR_RE.sub("", plain)
    plain = re.sub(r"\s+", " ", plain).strip()

    # Extract clean sentences from body, skipping throat-clearing openers
    raw_sents = re.split(r"(?<=[.!?])\s+", plain)
    good_sents = []
    for s in raw_sents:
        s = s.strip()
        if len(s) < 35 or len(s) > 165:
            continue
        if THROAT_CLEAR_RE.search(s):
            continue
        if s.endswith("?") and len(good_sents) == 0:
            continue
        good_sents.append(s)
        if len(good_sents) >= 4:
            break

    cat = post["category"]
    cat_tail = {
        "reglas-de-equipaje": "Consulta medidas exactas en cm, límite de peso en kg, bolso bajo asiento y tarifas.",
        "que-se-puede-llevar-en-el-equipaje-de-mano": "Revisa si pasa el control de seguridad, límites de 100 ml y cómo empacarlo sin recargos.",
        "regulaciones": "Normativa actualizada de cabina, control de seguridad y consejos para evitar cobros extra.",
        "marcas": "Compara medidas de cabina, peso, resistencia y modelos compatibles con aerolíneas.",
        "tipos": "Descubre ventajas, medidas estándar y cómo elegir la mejor opción para tu vuelo.",
        "barato": "Opciones económicas resistentes y compatibles con medidas de cabina y vuelos low cost.",
        "seguridad": "Consejos prácticos, candados TSA y medidas clave para proteger tu maleta de cabina.",
        "guias": "Guía paso a paso para organizar tu maleta de mano, ahorrar espacio y volar sin cargos.",
        "consejos": "Trucos prácticos de empaque para aprovechar cada centímetro de tu equipaje de mano.",
        "experiencias-y-tips-de-viajeros": "Consejos reales de viajeros frecuentes para volar solo con equipaje de cabina.",
        "aerolineas": "Normas de cabina, dimensiones oficiales y recomendaciones para embarcar sin sorpresas.",
        "curiosidades": "Datos claros y respuestas prácticas sobre medidas, peso y reglas del equipaje de mano.",
        "resenas": "Análisis detallado de dimensiones de cabina, capacidad, ruedas y durabilidad real.",
    }.get(cat, "Guía práctica sobre medidas, peso y reglas del equipaje de mano para volar sin cargos extra.")

    # Prefer a crisp informative sentence from content if it fits 125-158 chars
    for s in good_sents:
        if 125 <= len(s) <= 158 and not s.endswith("..."):
            return s

    # Combine concise subject + category value proposition cleanly within 130-158 chars
    base = title_clean
    if not base.endswith((".", "?", "!")):
        base += "."
    candidate = f"{base} {cat_tail}"
    if 120 <= len(candidate) <= 158:
        return candidate
    if len(candidate) > 158:
        # Shorten base cleanly
        short_base = build_seo_title(title_clean, max_len=64)
        short_base = short_base.replace(SITE_SUFFIX, "").strip()
        if not short_base.endswith((".", "?", "!")):
            short_base += "."
        candidate = f"{short_base} {cat_tail}"
        if len(candidate) <= 158:
            return candidate
        # Still > 158: trim tail to last complete clause
        fallback = f"{short_base} Medidas de cabina, peso permitido y consejos para volar sin recargos."
        if len(fallback) <= 158:
            return fallback
        return fallback[:157].rsplit(" ", 1)[0].rstrip(",;:") + "."

    # If too short, add a concise second sentence
    extra = " Evita recargos en puerta y prepara tu maleta de cabina."
    if len(candidate) + len(extra) <= 158:
        return candidate + extra
    return candidate


def slug_tokens(slug: str) -> set:
    return {t for t in re.split(r"[^a-z0-9]+", slug.lower()) if t and t not in STOPWORDS and len(t) >= 3}


def anchor_from_title(title: str) -> str:
    t = FLUFF_SUFFIX_RE.sub("", FLUFF_PREFIX_RE.sub("", title)).strip(" -–—:|")
    t = clean_text_scars(t)
    if len(t) > 68:
        t = build_seo_title(t, max_len=66).replace(SITE_SUFFIX, "").strip()
    return t


def build_internal_links_block(post: dict, pool: list, tok_map: dict) -> str:
    self_url = f"/{post['category']}/{post['slug']}/"
    cat = post["category"]
    links = []
    used = {self_url}

    # 1. Primary pillar link
    if cat in ("reglas-de-equipaje", "aerolineas", "regulaciones"):
        pillar_href, pillar_txt = "/medidas-equipaje-de-mano/", "tabla actualizada de medidas de equipaje de mano por aerolínea"
    else:
        pillar_href, pillar_txt = "/equipaje-de-mano/", "guía completa de equipaje de mano"
    links.append((pillar_href, pillar_txt))
    used.add(pillar_href)

    # 2. Core rule link matched by category/topic
    core_candidates = [
        ("/regulaciones/que-liquidos-estan-permitidos-en-el-equipaje-de-mano/", "regla de líquidos de 100 ml en cabina"),
        ("/regulaciones/cuales-son-las-restricciones-de-peso-para-el-equipaje-de-mano/", "límites de peso del equipaje de mano"),
        ("/reglas-de-equipaje/que-objetos-no-debes-llevar-en-tu-equipaje-de-mano/", "lista de objetos prohibidos en cabina"),
        ("/seguridad/seguro-para-maletas-de-viaje/", "coberturas del seguro para maletas de viaje"),
        ("/curiosidades/que-se-considera-como-equipaje-de-mano/", "qué se considera equipaje de mano y artículo personal"),
    ]
    if cat == "seguridad":
        core_order = [3, 4, 1, 2, 0]
    elif cat == "que-se-puede-llevar-en-el-equipaje-de-mano":
        core_order = [0, 2, 1, 4, 3]
    elif cat in ("reglas-de-equipaje", "aerolineas"):
        core_order = [1, 4, 0, 2, 3]
    else:
        core_order = [4, 1, 0, 2, 3]

    for idx in core_order:
        href, txt = core_candidates[idx]
        if href not in used:
            links.append((href, txt))
            used.add(href)
            break

    # 3. 2 closest topical siblings from indexable pool
    my_toks = tok_map.get(post["slug"], set())
    scored = []
    for cand in pool:
        c_url = f"/{cand['category']}/{cand['slug']}/"
        if c_url in used:
            continue
        c_toks = tok_map.get(cand["slug"], set())
        overlap = len(my_toks & c_toks)
        same_cat = 1 if cand["category"] == cat else 0
        ed_bonus = 1 if cand.get("editorial") else 0
        score = overlap * 5 + same_cat * 2 + ed_bonus
        if score > 0:
            scored.append((score, cand["slug"], c_url, anchor_from_title(cand["title"])))
    scored.sort(key=lambda x: (-x[0], x[1]))

    for _, _, href, txt in scored[:2]:
        if href not in used:
            links.append((href, txt))
            used.add(href)

    # Ensure at least 3 links
    if len(links) < 3:
        fallback_href = "/equipaje-de-mano/" if pillar_href != "/equipaje-de-mano/" else "/medidas-equipaje-de-mano/"
        fallback_txt = "guía completa de equipaje de mano" if fallback_href == "/equipaje-de-mano/" else "tabla de medidas por aerolínea"
        if fallback_href not in used:
            links.append((fallback_href, fallback_txt))
            used.add(fallback_href)

    a_tags = [f'<a href="{h}">{t}</a>' for h, t in links]
    if len(a_tags) == 4:
        prose = (
            f"Antes de cerrar tu maleta, te recomendamos revisar nuestra {a_tags[0]} y confirmar los detalles sobre "
            f"{a_tags[1]}. También puede resultarte útil consultar {a_tags[2]} y {a_tags[3]}."
        )
    elif len(a_tags) == 3:
        prose = (
            f"Para preparar tu vuelo sin contratiempos, consulta también nuestra {a_tags[0]}, revisa la normativa sobre "
            f"{a_tags[1]} y amplía información en {a_tags[2]}."
        )
    else:
        prose = f"Para completar la preparación de tu vuelo, consulta {' y '.join(a_tags)}."

    return f'\n<p data-internal-links="true">{prose}</p>\n'


def inject_internal_links(html: str, block: str) -> str:
    # Remove any previous injected block for idempotency
    html = re.sub(r'\n?<p data-internal-links="true">[\s\S]*?</p>\n?', "\n", html)
    # Insert right before the last <h2> if at least 2 <h2> tags exist
    h2s = list(re.finditer(r"<h2\b[^>]*>", html, re.I))
    if len(h2s) >= 2:
        pos = h2s[-1].start()
        return html[:pos] + block + html[pos:]
    return html + block


def main():
    posts = json.load(open(POSTS_PATH, encoding="utf-8"))
    seo = json.load(open(SEO_INDEX_PATH, encoding="utf-8"))
    merges = set(seo["merges"].keys())
    noindex = set(seo["noindex"])
    offtopic = set(seo["offTopicCategories"])

    editorial_slugs = set()
    editorial_posts = []
    if os.path.isdir(EDITORIAL_DIR):
        for fn in sorted(os.listdir(EDITORIAL_DIR)):
            if fn.endswith(".json"):
                e = json.load(open(os.path.join(EDITORIAL_DIR, fn), encoding="utf-8"))
                editorial_slugs.add(e["slug"])
                e["editorial"] = True
                editorial_posts.append(e)

    # First pass: clean YouTube links & grammar scars on ALL posts, enrich titles & metadata on indexable on-topic
    yt_removed = 0
    titles_enriched = 0
    scars_fixed = 0

    for p in posts:
        old_content = p.get("content", "")
        if "Play on YouTube" in old_content:
            yt_removed += 1
        new_content = clean_html_scars(old_content)
        if new_content != old_content:
            scars_fixed += 1
        p["content"] = new_content

        p["title"] = clean_text_scars(p.get("title", ""))

        is_live_ontopic = (
            p["slug"] not in merges
            and p["slug"] not in noindex
            and p["category"] not in offtopic
        )
        if not is_live_ontopic:
            continue

        if p["category"] == "que-se-puede-llevar-en-el-equipaje-de-mano":
            enriched = enrich_que_se_puede_llevar_title(p["title"])
            if enriched != p["title"]:
                p["title"] = enriched
                titles_enriched += 1

        p["seoTitle"] = build_seo_title(p["title"], max_len=60)
        p["description"] = build_meta_description(p)
        p["excerpt"] = p["description"]

    # Build pool of all indexable on-topic posts (including brand-new editorial posts)
    pool_by_slug = {}
    for p in posts:
        if p["slug"] not in merges and p["slug"] not in noindex and p["category"] not in offtopic:
            pool_by_slug[p["slug"]] = p
    for e in editorial_posts:
        pool_by_slug[e["slug"]] = e
    pool = list(pool_by_slug.values())
    tok_map = {item["slug"]: slug_tokens(item["slug"]) for item in pool}

    # Second pass: inject 3-4 contextual internal links into every non-editorial indexable on-topic post
    links_injected = 0
    for p in posts:
        if (
            p["slug"] in merges
            or p["slug"] in noindex
            or p["category"] in offtopic
            or p["slug"] in editorial_slugs
        ):
            continue
        block = build_internal_links_block(p, pool, tok_map)
        p["content"] = inject_internal_links(p["content"], block)
        links_injected += 1

    with open(POSTS_PATH, "w", encoding="utf-8") as fh:
        json.dump(posts, fh, ensure_ascii=False, indent=2)

    print(
        f"DONE: yt_cleaned={yt_removed}, content_cleaned={scars_fixed}, "
        f"titles_enriched={titles_enriched}, internal_links_injected={links_injected}, "
        f"ontopic_pool={len(pool)}"
    )


if __name__ == "__main__":
    main()
