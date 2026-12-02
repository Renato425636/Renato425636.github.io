# Product

<!-- impeccable:product-schema 1 -->

> Written by an autonomous agent from the owner's brief (no live interview was possible). Facts marked *(inferred)* came from the brief and repository evidence, not a confirmed answer.

## Platform

web

## Stack

Delegated: plain static HTML, CSS and a small vanilla JS file, served by GitHub Pages from `main` / root. No build step, no framework, no trackers or analytics. Fonts from Google Fonts are the only third-party request.

## Users

- **Primary:** hiring managers, staff/principal engineers and technical recruiters at companies hiring a Senior Data Engineer (often remote, international teams). They arrive from a CV, LinkedIn or a GitHub profile link, usually on a laptop between other tasks, and give the page one to three minutes. Their job: decide whether Renato is worth an interview, and find proof that he can design and operate governed data platforms. *(inferred)*
- **Secondary:** Brazilian recruiters and engineers who prefer Portuguese (PT-BR toggle).

## Product Purpose

A personal portfolio for Renato Assis Schiavon Parente, Senior Data Engineer in São Paulo. It turns the CV's claims into inspectable evidence (public repositories with tests and CI) and makes contact effortless. Success: a reviewer leaves knowing what he builds (governed data platforms on GCP/AWS, data infrastructure for AI agents), has opened at least one repo, and has an obvious way to email him or download the CV.

## Positioning

Data engineers usually show pipelines. Renato's distinct thread is **governance and security as engineering**: PII masking, tokenization, IAM/RBAC, KMS, access APIs and a metadata catalog that AI agents query with permissions respected. The public repos are reference implementations of those patterns, written from scratch, without employer code.

## Operating Context

- Visitors compare this page with a CV PDF and a GitHub profile open in other tabs.
- The repos are the proof; the page must link straight to them and say what each one demonstrates.
- Old URL `renato425636.github.io/analytics-repo/` is retired; the site now lives at `https://renato425636.github.io/`.

## Capabilities and Constraints

- English by default, PT-BR toggle; both languages must say the same thing.
- Light and dark themes (follows the OS, manual override remembered).
- Every experience fact comes only from `~/career-ops/cv.md`. Improvement metrics are written as percentages exactly as in the CV (~92% faster processing, ~99% less time to grant access, ~43% of legacy pipelines). No before/after time pairs.
- Never mention or link private repositories that contain employer code (the owner keeps that list outside this public repo). Never name employer clients or business units; only the employers (Nio, Itaú Unibanco).
- No phone number anywhere on the site.

## Brand Commitments

- Name as written: Renato Assis Schiavon Parente (short form: Renato Parente).
- Voice: plain, direct, senior. Concrete nouns, no buzzword soup, no hype.

## Evidence on Hand

- `cv.md` (experience, skills, certifications, education).
- Public repos: `gcp-data-governance-terraform`, `pii-guard`, `agentic-data-catalog`, `data-access-api`, `dbt-lakehouse-template`, `streaming-ingestion-reference`, `hephaestus-metric-forge` (availability checked at deploy time).
- CV PDFs: `cv-renato-parente-en.pdf`, `cv-renato-parente-pt.pdf`.
- No testimonials, logos, client names or benchmarks exist; do not fabricate any.

## Product Principles

1. Prove, don't claim: every claim on the page points at a repo or a CV line.
2. A reviewer should understand the specialty in one viewport.
3. Restraint is credibility: fewer, verifiable statements beat many big ones.
4. The two languages are one product.

## Accessibility & Inclusion

WCAG 2.2 AA contrast in both themes, full keyboard navigation, visible focus, `prefers-reduced-motion` respected, works at 320px wide.
