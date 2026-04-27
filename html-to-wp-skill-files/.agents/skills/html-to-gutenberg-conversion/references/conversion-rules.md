# HTML to Gutenberg Conversion Rules

## Supported input envelope

Best supported: semantic static HTML, real text nodes, normal images, simple flex/grid layouts, standard responsive CSS, links, buttons, headings, lists, cards, heroes, testimonials, and pricing sections.

Weakly supported: pseudo-elements, complex nested grids, absolute positioning, SVG-heavy layouts, external fonts, and third-party embeds.

Unsupported or warning-only: scripts, React/Vue/Svelte app state, checkout widgets, login forms, calculators, booking widgets, canvas/WebGL, cross-origin iframes, carousels requiring JavaScript, and maps requiring API keys.

## Required warnings

Warn when detecting form, script-driven UI, iframe, canvas, local file assets, blob URLs, external hotlinked images, missing alt text, fixed widths wider than mobile viewport, unknown custom elements, or pseudo-element content.
