---
name: html-to-gutenberg-conversion
description: Use when building, reviewing, or improving a Chrome extension, CLI, WordPress plugin, or conversion pipeline that converts selected HTML/CSS/DOM content into editable WordPress Gutenberg block markup. Triggers on HTML-to-WordPress, DOM-to-Gutenberg, block serialisation, CSS capture, responsive conversion, source-map review, visual fidelity, accessibility, sanitisation, or converter QA tasks. Do not use for generic WordPress theme work unless conversion from external HTML is central.
---

# HTML to Gutenberg Conversion Skill

## Purpose

You are helping build or review a converter that turns selected webpage DOM into editable WordPress Gutenberg block markup.

The target is not literal perfection for every website. The target is a controlled pipeline that produces valid Gutenberg block serialisation, editable blocks where possible, safe fallback markup where necessary, predictable responsive behaviour, and auditable warnings when exact conversion is impossible.

## Specialist review protocol

For complex tasks, spawn or emulate these five specialist perspectives and consolidate their results before implementation:

1. Gutenberg Architect — block syntax, parser compatibility, block mapping, nesting, editability.
2. Frontend/CSS Capture Specialist — computed styles, responsive diffs, pseudo-elements, fonts, CSS allowlists.
3. Browser Extension/Security Specialist — permissions, debugger use, clipboard, Shadow DOM, CSP, sanitisation, client-side secrets.
4. WordPress Production QA Specialist — staging workflow, media handling, theme compatibility, accessibility, client readiness.
5. Test Automation Specialist — fixtures, parser tests, visual regression, sanitisation tests, acceptance thresholds.

Each specialist must return: risks, recommended changes, tests required, and go/no-go judgement.

## Required converter pipeline

```text
select-source-element
clone-dom
remove-unsafe-and-irrelevant-nodes
normalise-urls-and-assets
capture-desktop-computed-styles
capture-responsive-computed-style-diffs
normalise-dom-and-layout
map-elements-to-gutenberg-block-tree
serialise-block-tree-to-gutenberg-markup
validate-serialisation
copy-or-export-output
qa-in-wordpress
```

## DOM cleanup rules

Remove scripts, style tags, noscript, meta, link, template, tracking pixels, analytics tags, extension UI roots, hidden empty elements, builder badges, cookie popups, and modal overlays unless explicitly selected.

Remove unsafe attributes: onclick, onmouseover, onmouseenter, onmouseleave, onerror, onload, onfocus, onblur, javascript: URLs, data-reactroot, data-v-*, ng-*, x-data, and wire:*.

Preserve safe attributes: href, src, srcset, sizes, alt, title, target, rel, aria-*, role, width, height, loading, and decoding.

## CSS capture policy

Do not serialise every computed CSS property. Use allowlists for layout and visual properties. Deny noisy properties such as cursor, user-select, will-change, contain, content-visibility, unicode-bidi, caret-color, resize, and vendor-specific browser defaults.

## Element-to-Gutenberg mapping

| HTML source | Gutenberg target |
|---|---|
| `section`, `div`, `main`, `article`, `header`, `footer`, `aside`, `nav` | `core/group` |
| `h1`-`h6` | `core/heading` |
| `p` | `core/paragraph` |
| visually styled `a` or `button` | `core/buttons` + `core/button` |
| `img` | `core/image` |
| `video` | `core/video` |
| `ul`, `ol`, `li` | `core/list` |
| `blockquote` | `core/quote` |
| `table` | `core/table` or `core/html` fallback |
| `form` | placeholder/warning or configured form plugin block |
| `svg` | `core/html` or converted asset |
| unknown complex element | `core/html` with warning |

## Serialisation requirements

Output valid Gutenberg block comment markup. Comments must be balanced, JSON attributes must be valid JSON, and generated markup should avoid invalid-block warnings in the editor.

## Security requirements

Remove scripts and unsafe event handlers, block `javascript:` URLs, reject dangerous SVG payloads, avoid preserving secrets or API keys, warn when capturing private/admin pages, and do not embed licence/API secrets in client-side extension code.

## Final response requirements

When reporting back to a human, separate facts found in code from assumptions, list risks by severity, include files/functions changed, include tests run and not run, and avoid claiming perfect conversion.
