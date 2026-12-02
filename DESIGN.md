---
name: Renato Parente · Portfolio
description: Security printing for a data-governance engineer. Two inks on security paper, guilloche seals drawn from a hash.
colors:
  security-paper: "#e8eee9"
  paper-band: "#dde6df"
  petrol-ink: "#10353a"
  petrol-ink-soft: "#39575a"
  rule: "#b3c4bb"
  rule-strong: "#7f9a93"
  serial-vermilion: "#ad2f1c"
  serial-ink: "#ffffff"
  code-ground: "#d6e1da"
  intaglio-field: "#0f3a40"
  intaglio-field-deep: "#0b2d32"
  on-field: "#e7f0ea"
  on-field-soft: "#a9c6bf"
  engrave-line: "#6f9e98"
  serial-on-field: "#f08c70"
  dark-paper: "#0d2629"
  dark-paper-band: "#102e32"
  dark-ink: "#dbe8e2"
  dark-ink-soft: "#9db9b2"
  dark-rule: "#26484c"
  dark-field: "#08191b"
  dark-engrave-line: "#3f7a75"
typography:
  display:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(2.75rem, 0.9rem + 8.4vw, 6rem)"
    fontWeight: 800
    lineHeight: 0.92
    letterSpacing: "-0.01em"
  heading:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(2rem, 1.2rem + 3.2vw, 3.25rem)"
    fontWeight: 800
    lineHeight: 1.1
    letterSpacing: "-0.015em"
  subheading:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(1.5rem, 1.1rem + 1.6vw, 2.125rem)"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "-0.01em"
  lead:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "1.25rem"
    fontWeight: 400
    lineHeight: 1.5
  body:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "Martian Mono, ui-monospace, Menlo, monospace"
    fontSize: "0.6875rem"
    fontWeight: 500
    lineHeight: 1.9
    letterSpacing: "0.08em"
  data:
    fontFamily: "Martian Mono, ui-monospace, Menlo, monospace"
    fontSize: "0.8125rem"
    fontWeight: 400
    lineHeight: 1.6
rounded:
  none: "0px"
  print: "2px"
spacing:
  "1": "4px"
  "2": "8px"
  "3": "12px"
  "4": "16px"
  "5": "24px"
  "6": "32px"
  "7": "48px"
  "8": "72px"
  "9": "112px"
components:
  button-primary:
    backgroundColor: "{colors.serial-on-field}"
    textColor: "{colors.intaglio-field-deep}"
    rounded: "{rounded.print}"
    padding: "0 24px"
    height: "48px"
  button-secondary:
    backgroundColor: "transparent"
    textColor: "{colors.on-field}"
    rounded: "{rounded.print}"
    padding: "0 24px"
    height: "48px"
  toggle-segment-active:
    backgroundColor: "{colors.on-field}"
    textColor: "{colors.intaglio-field}"
    rounded: "{rounded.print}"
    size: "44px"
  code-inline:
    backgroundColor: "{colors.code-ground}"
    textColor: "{colors.petrol-ink}"
    rounded: "{rounded.print}"
    padding: "0 0.35em"
---

# Design System: Renato Parente · Portfolio

## Overview

**North star: the verifiable document.** Renato's specialty is governance and security for data platforms, so the site is printed the way documents meant to be verified are printed: banknotes, cheques and certificates. Two inks on security paper, guilloche seals, microprint rules, a serial number in opposite corners. The metaphor is structural, not decorative: every claim on the page points to a CV line or a repository, and every public repository carries a seal drawn deterministically from a hash of its name (same input, same seal, the way deterministic tokenization works).

The page alternates between two materials. The **intaglio field** (deep petrol) carries the opening and the close, where the name, the thesis and the actions live. The **security paper** carries the evidence: case studies, the numbered register of repositories, design docs, career, stack. The paper is read like a ledger: hairline rules, a 2px ink rule opening every list, labels in mono, no boxes.

This world refuses the two category defaults for engineer portfolios: the dark terminal with a neon accent, and the SaaS hero with a big-number stats row.

Key characteristics:
- Committed colour: the petrol field owns the first and last viewport in both themes.
- Vermilion is the serial ink. It marks serials, register numbers, figures and the one primary action, nothing else.
- Wide engraved-feeling capitals (Archivo at 118–125% width) for the name and headings; mono only for data.
- Generated linework (guilloche bands, wave bundles) is the only illustration.

## Colors

### Primary
- **Intaglio field** (`intaglio-field`): ground of the hero and the close. In dark mode it deepens to `dark-field`.
- **Petrol ink** (`petrol-ink`): all text on paper; the 2px rule that opens each list.

### Secondary
- **Serial vermilion** (`serial-vermilion` on paper, `serial-on-field` on the field and in dark mode): serial numbers, register numbers (Nº 01), case figures, link arrows, focus rings, the primary button.

### Neutral
- **Security paper** (`security-paper`) and **paper band** (`paper-band`, used once, for the design-docs band).
- **Petrol ink soft** for secondary text (6.6:1 on paper). Never grey: every neutral is tinted from the petrol hue.
- **Rule** and **rule strong** for hairlines and empty states.
- **Engrave line** for guilloche and wave linework on the field.

### Dark mode
The reverse of the note: paper becomes `dark-paper`, ink becomes `dark-ink`, the field becomes `dark-field`. Same roles, same two inks. Follows `prefers-color-scheme`, with a remembered manual override (`data-theme`).

### Named Rules
- **The Two Inks Rule.** Petrol and vermilion are the only inks. A third hue is a new world, not an accent.
- **The Serial Rule.** Vermilion is spent only on things that identify or count (serials, numbers, figures) and on the single primary action.

## Typography

Two self-hosted families (`assets/fonts/`, WOFF2, latin + latin-ext): **Archivo** variable (weight 100–900, width 62–125%) and **Martian Mono** variable.

### Hierarchy
- **Display** (name, "Let's talk"): Archivo 800, width 125%, uppercase, line-height 0.92.
- **Heading** (section h2): Archivo 800, width 118%, sentence case.
- **Subheading** (case titles): Archivo 700, width 110%.
- **Lead** (thesis, register ledes): Archivo 400 at 1.25rem.
- **Body**: Archivo 400 at 1.0625rem / 1.6, measure under 72ch.
- **Label** (dt labels such as CONTEXT, DECISION): Martian Mono 500, uppercase, 0.08em tracking.
- **Data** (dates, repo names, stacks, serials): Martian Mono 400.

### Named Rules
- **Mono is for data.** Dates, identifiers, repository names, stacks and serials. Never for prose or headings that are not identifiers.
- **No eyebrows.** No label sits above a heading; metadata goes below it.

## Layout

- Content width 76rem, gutter `clamp(1rem, 4vw, 3rem)`.
- Section head: heading (5 of 12 columns) beside a lede (7 of 12), bottom-aligned; stacks below 960px.
- Ledger rows: a fixed label column (11rem for case labels, 9.5rem in the register, 13rem for career dates, 16rem for stack groups) beside a fluid column; collapse to one column below 640px.
- Rhythm: sections are `112px` top / `72px` bottom; list rows `24–48px`. More space above a heading than below it.
- Microprint rules (12px tall, 6px text, aria-hidden) separate major passages; they are the only dividers besides hairlines.

## Elevation & Depth

Flat. Printed matter has no shadows. Depth comes from the two materials (field versus paper) and from ink weight: a 2px ink rule opens a list, 1px hairlines divide its rows. No box-shadow anywhere.

## Shapes

Rectangles with a 2px radius at most (`rounded.print`). Circles exist only as seals and their frames.

## Components

### Buttons
- **Primary** (`button-primary`): vermilion fill, deep petrol text, 48px tall, 2px radius. One per viewport (Email me).
- **Secondary** (`button-secondary`): 1px border in on-field at 55%, transparent fill; hover tints the fill 10% and draws a second outline 3px outside, like a double engraved frame.
- **Quiet**: same as secondary with no border (GitHub, LinkedIn).
- All carry a 18px stroke icon from the inline sprite (1.6 stroke).

### Navigation
A single top bar set into the field: monogram seal, plain text links (hidden below 960px), EN/PT segmented toggle, theme toggle. Targets are 44px minimum.

### Case study (signature)
Header column (title, `Employer · dates` in mono, one vermilion figure) beside a `dl.cdri` ledger with four rows: Context, Decision, Rejected alternatives, Impact. Figures inside the Impact row are bold ink.

### Register entry (signature)
Numbered list item: `Nº 0n` in vermilion, a 9rem guilloche seal generated from the repo name, then the repo name in mono with an arrow, a lede, the same four-row ledger and the stack in mono. An unpublished repository keeps its number and shows an empty dashed seal plus "In preparation": the slot is reserved, never hidden.

### Guilloche seal and rosette (signature)
`main.js` hashes a name (FNV-1a), seeds mulberry32 and draws 4–5 bands, each a modulated circle repeated with a small rotation per copy. The hero rosette (seeded from Renato's name) engraves itself once on load with a stroke-dash animation (2.2s, exponential ease-out, staggered per band); register seals turn slowly on hover. Both are static under `prefers-reduced-motion`.

## Do's and Don'ts

### Do:
- Pair every claim with its source: a CV figure, or a repository.
- Write improvement metrics as percentages exactly as in the CV.
- Keep EN and PT-BR in the same element pair (`<span lang="en">` / `<span lang="pt-BR">`), so they never drift.
- Draw new illustrations as generated linework in engrave-line ink.

### Don't:
- Don't add a stats row of big numbers under the hero.
- Don't use cards with shadows, rounded tiles or icon tiles above headings.
- Don't introduce a third ink, gradients or glow.
- Don't put mono on prose.
- Don't show the phone number anywhere.
