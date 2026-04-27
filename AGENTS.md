# AGENTS.md

## Repository purpose

This repository contains or supports an HTML-to-Gutenberg conversion workflow. The main goal is to convert selected static webpage DOM into valid, editable WordPress block markup with safe fallbacks and explicit warnings.

## Working agreements

- Prefer small, testable changes over broad rewrites.
- Keep converter stages separate: selection, capture, cleanup, CSS extraction, responsive diffing, mapping, serialisation, validation, export.
- Never silently discard user-facing content.
- Never claim perfect conversion across arbitrary websites.
- Preserve editability over pixel perfection unless the task explicitly asks for pixel matching.
- Treat external HTML as untrusted input.
- Do not add client-side secrets to browser extension bundles.
- Add or update fixtures when changing conversion behaviour.
- Run parser, sanitisation, and fixture tests after converter changes.

## WordPress/Gutenberg requirements

- Generated output must use valid Gutenberg block comments.
- Core blocks should use expected delimiter naming conventions.
- Block JSON attributes must be valid JSON.
- Nested block comments must be balanced.
- Generated markup should avoid invalid-block warnings in the editor.
- Prefer native core blocks; use `core/html` only as a safe fallback.

## Security requirements

- Strip scripts and unsafe event attributes.
- Block `javascript:` URLs.
- Warn before capturing private/logged-in/admin pages.
- Avoid broad browser permissions unless needed and documented.
- Use real Shadow DOM for injected extension UI where possible.
- Do not preserve or serialise credentials, tokens, or API keys from source pages.
