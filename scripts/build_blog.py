"""Build the blog pages (blog/index.html and one page per article).

Shared chrome (bar, sprite, footer) is taken from index.html so the blog
never drifts from the home page. Run: python3 scripts/build_blog.py
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).parents[1]
HOME = (ROOT / "index.html").read_text(encoding="utf-8")

_s = HOME.index('<svg width="0" height="0"')
SPRITE = HOME[_s:HOME.index("</svg>", _s) + 6]

HEAD = """<!doctype html>
<html lang="en" data-title-en="{title_en}" data-title-pt="{title_pt}" data-desc-en="{desc_en}" data-desc-pt="{desc_pt}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_pt}</title>
<meta name="description" content="{desc_pt}">
<meta name="author" content="Renato Assis Schiavon Parente">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#0f3a40">
<meta property="og:title" content="{title_pt}">
<meta property="og:description" content="{desc_pt}">
<meta property="og:type" content="{og_type}">
<meta property="og:url" content="https://renato425636.github.io{path}">
<link rel="canonical" href="https://renato425636.github.io{path}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/archivo-wdth-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/styles.css">
<script>
  (function () {{
    try {{
      var t = localStorage.getItem('theme');
      if (t === 'light' || t === 'dark') document.documentElement.setAttribute('data-theme', t);
      if (localStorage.getItem('lang') === 'pt') document.documentElement.setAttribute('lang', 'pt-BR');
    }} catch (e) {{}}
  }})();
</script>
</head>
<body>
<a class="skip" href="#main"><span lang="en">Skip to content</span><span lang="pt-BR">Pular para o conteúdo</span></a>
"""

BAR = """  <nav class="bar" aria-label="Primary">
    <a class="bar__mark" href="/" aria-label="Renato Parente, home">
      <svg viewBox="0 0 32 32" aria-hidden="true"><use href="#i-seal"/></svg>
      <span>RP</span>
    </a>
    <ul class="bar__links">
      <li><a href="/#work"><span lang="en">Work</span><span lang="pt-BR">Trabalho</span></a></li>
      <li><a href="/#code"><span lang="en">Code</span><span lang="pt-BR">Código</span></a></li>
      <li><a href="/#design-docs">Design docs</a></li>
      <li><a href="/#career"><span lang="en">Career</span><span lang="pt-BR">Carreira</span></a></li>
      <li><a href="/blog/"{blog_current}>Blog</a></li>
    </ul>
    <div class="bar__tools">
      <div class="lang" role="group" aria-label="Language / Idioma">
        <button type="button" data-set-lang="en" aria-pressed="true">EN</button>
        <button type="button" data-set-lang="pt" aria-pressed="false">PT</button>
      </div>
      <button type="button" class="theme" data-toggle-theme>
        <svg viewBox="0 0 24 24" aria-hidden="true" class="theme__sun"><use href="#i-sun"/></svg>
        <svg viewBox="0 0 24 24" aria-hidden="true" class="theme__moon"><use href="#i-moon"/></svg>
        <span class="sr"><span lang="en">Switch colour theme</span><span lang="pt-BR">Trocar o tema de cores</span></span>
      </button>
    </div>
  </nav>
"""

FOOT = """<footer class="note note--close" id="contact" aria-labelledby="contact-h">
  <svg class="note__waves" aria-hidden="true" focusable="false"></svg>
  <div class="close">
    <p class="serial serial--tl" aria-hidden="true">RP 425636 · SP</p>
    <h2 id="contact-h"><span lang="en">Let's talk</span><span lang="pt-BR">Vamos conversar</span></h2>
    <p class="close__lede"><span lang="en">Questions about an article, or a role you think fits? Email is the fastest way to reach me.</span><span lang="pt-BR">Dúvida sobre um artigo, ou uma vaga que combina comigo? E-mail é o jeito mais rápido de falar comigo.</span></p>
    <a class="close__mail" href="mailto:renatoassisparente@gmail.com">renatoassisparente@gmail.com</a>
    <div class="colophon">
      <p>© 2026 Renato Assis Schiavon Parente</p>
      <p><a href="/">Portfolio</a> · <a href="/blog/">Blog</a> · <a href="https://github.com/Renato425636">GitHub</a> · <a href="https://linkedin.com/in/renato-assis-schiavon-parente" rel="me">LinkedIn</a></p>
    </div>
  </div>
</footer>

"""


def page(*, path: str, title_en: str, title_pt: str, desc_en: str, desc_pt: str, og_type: str,
         hero: str, main: str, blog_current: bool = True, extra_js: str = "") -> str:
    head = HEAD.format(title_en=title_en, title_pt=title_pt, desc_en=desc_en, desc_pt=desc_pt, og_type=og_type, path=path)
    bar = BAR.format(blog_current=' aria-current="page"' if blog_current else "")
    return (head + '\n<header class="note post-hero" id="top">\n  <svg class="note__waves" aria-hidden="true" focusable="false"></svg>\n'
            + bar + hero + "</header>\n\n<main id=\"main\">\n" + main + "</main>\n\n" + FOOT + SPRITE
            + '\n<script src="/main.js" defer></script>\n' + extra_js + "</body>\n</html>\n")


# ---------------------------------------------------------------- articles
# Every article exists in Portuguese and English: scripts/blog-src/<slug>.pt.html and .en.html.
# Both are rendered on the same page and the site's EN/PT toggle shows one of them.
ARTICLES = [
    {
        "slug": "acesso-por-api",
        "title": {"pt": "De 20 minutos para 10 segundos: acesso a dados por API",
                  "en": "From 20 minutes to 10 seconds: data access through an API"},
        "lede": {"pt": "Como uma camada de APIs stateless e multi-tenant tirou o provisionamento de acesso do caminho crítico, e quais conceitos de design sustentam essa decisão.",
                 "en": "How a stateless, multi-tenant API layer took access provisioning off the critical path, and which design concepts hold that decision up."},
        "date": "2026-12-02",
        "date_label": {"pt": "2 dez 2026", "en": "2 Dec 2026"},
        "tags": {"pt": ["APIs", "GraphQL", "Governança", "Arquitetura"], "en": ["APIs", "GraphQL", "Governance", "Architecture"]},
    },
    {
        "slug": "pii-nas-consultas",
        "title": {"pt": "Como tirar o PII das consultas analíticas sem travar o time",
                  "en": "Removing PII from analytical queries without slowing teams down"},
        "lede": {"pt": "Mascaramento, tokenização, criptografia e um ID de cliente pseudonimizado, oferecidos como serviço para 5.000+ tabelas em 45 projetos GCP.",
                 "en": "Masking, tokenization, encryption and a pseudonymized customer ID, offered as a service to 5,000+ tables in 45 GCP projects."},
        "date": "2026-12-02",
        "date_label": {"pt": "2 dez 2026", "en": "2 Dec 2026"},
        "tags": {"pt": ["Segurança", "PII", "Governança", "APIs"], "en": ["Security", "PII", "Governance", "APIs"]},
    },
    {
        "slug": "compartilhar-sem-copiar",
        "title": {"pt": "Compartilhar dados entre 15 times sem copiar tabelas",
                  "en": "Sharing data across 15 teams without copying tables"},
        "lede": {"pt": "Data sharing por referência com BigQuery Analytics Hub, exposto numa API com políticas de acesso, auditoria e rate limiting.",
                 "en": "Sharing by reference with BigQuery Analytics Hub, exposed through an API with access policies, auditing and rate limiting."},
        "date": "2026-12-02",
        "date_label": {"pt": "2 dez 2026", "en": "2 Dec 2026"},
        "tags": {"pt": ["Data Mesh", "Plataforma", "APIs", "Governança"], "en": ["Data Mesh", "Platform", "APIs", "Governance"]},
    },
    {
        "slug": "migracao-serverless",
        "title": {"pt": "Migrar pipelines legados para serverless sem perder a confiança no dado",
                  "en": "Migrating legacy pipelines to serverless without losing trust in the data"},
        "lede": {"pt": "~43% dos pipelines legados migrados para AWS Glue, Athena e S3, com processamento ~92% mais rápido e portões de qualidade em cada etapa.",
                 "en": "~43% of legacy pipelines moved to AWS Glue, Athena and S3, with ~92% faster processing and quality gates at every step."},
        "date": "2026-12-02",
        "date_label": {"pt": "2 dez 2026", "en": "2 Dec 2026"},
        "tags": {"pt": ["AWS", "Serverless", "Qualidade de dados", "Arquitetura"], "en": ["AWS", "Serverless", "Data quality", "Architecture"]},
    },
    {
        "slug": "catalogo-para-agentes",
        "title": {"pt": "Um catálogo de dados como contexto para agentes de IA",
                  "en": "A data catalog as context for AI agents"},
        "lede": {"pt": "Metadados, lineage, descrições semânticas e políticas de acesso de 5.000+ tabelas, para que agentes escolham a tabela certa sem atravessar permissões.",
                 "en": "Metadata, lineage, semantic descriptions and access policies for 5,000+ tables, so agents pick the right table without crossing permissions."},
        "date": "2026-12-02",
        "date_label": {"pt": "2 dez 2026", "en": "2 Dec 2026"},
        "tags": {"pt": ["Dados para IA", "Data Catalog", "Governança", "dbt"], "en": ["Data for AI", "Data Catalog", "Governance", "dbt"]},
    },
    {
        "slug": "um-bilhao-de-requisicoes",
        "title": {"pt": "1 bilhão de requisições em 2 dias: o que um incidente ensinou sobre proteger uma API",
                  "en": "1 billion requests in 2 days: what an incident taught me about protecting an API"},
        "lede": {"pt": "Um postmortem sem culpados: erros, custo mais de 3.000% acima do normal e as quatro defesas que vieram depois (token bucket, 409, auditoria e alertas).",
                 "en": "A blameless postmortem: errors, cost more than 3,000% above normal, and the four defences that came after (token bucket, 409, auditing and alerts)."},
        "date": "2026-12-02",
        "date_label": {"pt": "2 dez 2026", "en": "2 Dec 2026"},
        "tags": {"pt": ["APIs", "Resiliência", "Rate limiting", "Postmortem"], "en": ["APIs", "Resilience", "Rate limiting", "Postmortem"]},
    },
]

QUEUE: list = []


LANGS = (("pt", "pt-BR"), ("en", "en"))


def bi(d: dict, tag: str = "span", cls: str = "") -> str:
    c = f' class="{cls}"' if cls else ""
    return "".join(f'<{tag}{c} lang="{code}">{d[k]}</{tag}>' for k, code in (("en", "en"), ("pt", "pt-BR")))


def words(html: str) -> int:
    return len(re.sub(r"<[^>]+>", " ", html).split())


def build_article(a: dict) -> None:
    bodies = {k: (ROOT / "scripts" / "blog-src" / f"{a['slug']}.{k}.html").read_text(encoding="utf-8") for k, _ in LANGS}
    mins = {k: max(1, round(words(v) / 210)) for k, v in bodies.items()}
    a["minutes"] = mins
    meta = {k: f'<time datetime="{a["date"]}">{a["date_label"][k]}</time></span><span><b>{mins[k]} min</b> {"de leitura" if k == "pt" else "read"}</span><span>{" · ".join(a["tags"][k])}' for k, _ in LANGS}
    hero = f"""  <div class="note__body">
    <div class="note__rosette" aria-hidden="true"><svg class="rosette" data-rosette="{a['slug']}" viewBox="-500 -500 1000 1000"></svg></div>
    <div class="note__text">
      <p class="post-crumb"><a href="/blog/">Blog</a> / <span lang="en">Article</span><span lang="pt-BR">Artigo</span></p>
      <h1 class="post-hero__title">{bi(a['title'])}</h1>
      <p class="post-hero__lede">{bi(a['lede'])}</p>
      <p class="post-meta" lang="en"><span>{meta['en']}</span></p>
      <p class="post-meta" lang="pt-BR"><span>{meta['pt']}</span></p>
    </div>
  </div>
"""
    blocks = []
    for k, code in LANGS:
        sections = re.findall(r'<h2 id="([^"]+)">([^<]+)</h2>', bodies[k])
        toc = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in sections)
        label = "Neste artigo" if k == "pt" else "In this article"
        blocks.append(f"""  <div class="post" lang="{code}">
    <nav class="toc" aria-label="{label}"><p>{label}</p><ol>{toc}</ol></nav>
    <article class="prose">
{bodies[k]}
    </article>
  </div>
""")
    out = ROOT / "blog" / a["slug"] / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(path=f"/blog/{a['slug']}/", title_en=f"{a['title']['en']} · Renato Parente", title_pt=f"{a['title']['pt']} · Renato Parente",
                        desc_en=a["lede"]["en"], desc_pt=a["lede"]["pt"], og_type="article", hero=hero, main="".join(blocks), extra_js=TOC_JS), encoding="utf-8")


TOC_JS = """<script>
(function () {
  var links = document.querySelectorAll('.toc a');
  if (!('IntersectionObserver' in window) || !links.length) return;
  var map = {};
  links.forEach(function (l) { map[l.getAttribute('href').slice(1)] = l; });
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) {
        links.forEach(function (l) { l.classList.remove('is-active'); });
        var l = map[e.target.id]; if (l) l.classList.add('is-active');
      }
    });
  }, { rootMargin: '0px 0px -70% 0px' });
  Object.keys(map).forEach(function (id) { var s = document.getElementById(id); if (s) io.observe(s); });
})();
</script>
"""


def build_index() -> None:
    rows = []
    for n, a in enumerate(ARTICLES, 1):
        meta = "".join(f'<p class="post-row-meta" lang="{code}"><time datetime="{a["date"]}">{a["date_label"][k]}</time><span>{a["minutes"][k]} min</span><span>{" · ".join(a["tags"][k])}</span></p>' for k, code in LANGS)
        rows.append(f"""      <li class="reg">
        <p class="reg__no">Nº {n:02d}</p>
        <div class="reg__seal"><svg class="seal" data-seal="{a['slug']}" viewBox="-100 -100 200 200" aria-hidden="true"></svg></div>
        <div class="reg__body">
          <h3 class="post-title"><a href="/blog/{a['slug']}/">{bi(a['title'])}</a></h3>
          <p class="reg__lede">{bi(a['lede'])}</p>
          {meta}
        </div>
      </li>""")
    for k, (t, d) in enumerate(QUEUE, len(ARTICLES) + 1):
        rows.append(f"""      <li class="reg is-pending">
        <p class="reg__no">Nº {k:02d}</p>
        <div class="reg__seal"><svg class="seal" data-seal="queue-{k}" viewBox="-100 -100 200 200" aria-hidden="true"></svg></div>
        <div class="reg__body">
          <h3><span class="reg__name">{bi(t)}</span></h3>
          <p class="reg__lede">{bi(d)}</p>
          <p class="status"><span lang="en">In preparation</span><span lang="pt-BR">Em preparação</span></p>
        </div>
      </li>""")
    hero = """  <div class="note__body">
    <div class="note__rosette" aria-hidden="true"><svg class="rosette" data-rosette="blog-renato-parente" viewBox="-500 -500 1000 1000"></svg></div>
    <div class="note__text">
      <h1 class="post-hero__title blog-hero__title"><span lang="en">Engineering notes</span><span lang="pt-BR">Notas de engenharia</span></h1>
      <p class="post-hero__lede"><span lang="en">Decisions from real data platforms, written up with the context, the design concepts behind them and the result. Anonymized, with no employer internals.</span><span lang="pt-BR">Decisões de plataformas de dados reais, escritas com o contexto, os conceitos de design por trás e o resultado. Anonimizadas, sem detalhes internos de empregador.</span></p>
      <p class="post-meta"><span lang="en">APIs · Architecture · Governance · Platform</span><span lang="pt-BR">APIs · Arquitetura · Governança · Plataforma</span></p>
    </div>
  </div>
"""
    main = f"""  <section class="sec" aria-labelledby="posts-h">
    <div class="sec__head">
      <h2 id="posts-h"><span lang="en">Articles</span><span lang="pt-BR">Artigos</span></h2>
      <p class="sec__lede"><span lang="en">Each article follows the same structure as the case studies on the home page: context, decision, the concepts that hold it up, and the impact, with figures taken from my CV.</span><span lang="pt-BR">Cada artigo segue a mesma estrutura dos cases da página inicial: contexto, decisão, os conceitos que a sustentam e o impacto, com números tirados do meu CV.</span></p>
    </div>
    <ol class="register posts">
{chr(10).join(rows)}
    </ol>
  </section>
"""
    (ROOT / "blog").mkdir(exist_ok=True)
    (ROOT / "blog" / "index.html").write_text(page(path="/blog/", title_en="Engineering notes · Renato Parente", title_pt="Notas de engenharia · Renato Parente",
        desc_en="Articles on data platform decisions: APIs, architecture, governance and platform engineering.",
        desc_pt="Artigos sobre decisões de plataforma de dados: APIs, arquitetura, governança e engenharia de plataforma.",
        og_type="website", hero=hero, main=main), encoding="utf-8")


if __name__ == "__main__":
    for a in ARTICLES:
        build_article(a)
    build_index()
    print("built", [a["slug"] for a in ARTICLES])
