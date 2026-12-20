# Asset Guidelines

## 1. General principles

Theme assets should be distinctive, locally available, optimized, accessible, and safe to load inside Scrinium IDE. Prefer vector artwork for interface symbols and scalable ornamentation. Use raster artwork where painterly detail or texture materially improves the design.

## 2. Recommended formats

| Asset type | Preferred format | Notes |
| --- | --- | --- |
| UI icons | SVG | Simple geometry and consistent viewBox |
| Logos and symbols | SVG | Raster fallback only if needed |
| Borders and ornamentation | SVG | Avoid expensive filters |
| Illustrations | WebP or AVIF | Size for intended display dimensions |
| Small textures | WebP | Keep file sizes modest |
| Fonts | WOFF2 | Bundle only required weights/subsets |
| Tokens | JSON | Validate against schema |
| Styles | CSS | Scope to theme host |

Application installer icons such as ICO or ICNS belong to Scrinium's application packaging, not an ordinary theme package, unless a future host API explicitly supports theme-specific window icons.

## 3. SVG safety

SVG is XML and can contain active or externally linked content. Scrinium must sanitize SVGs before rendering or converting them to data URLs.

Do not include `<script>` elements, event-handler attributes such as `onclick`, `foreignObject`, embedded HTML, external URLs, remote images, linked stylesheets, or untrusted data URLs. Avoid unnecessary filters, enormous path collections, and excessive nested groups.

Use a valid `viewBox`, accessible labels where appropriate, and `currentColor` or supported theme tokens for recolorable icons.

## 4. CSS restrictions

- Scope selectors to the theme root or documented component hooks.
- Do not style arbitrary host elements outside the theme container.
- Do not use remote `@import`, remote `url()`, or remote fonts.
- Avoid global resets and broad selectors that can break Monaco or host controls.
- Never hide governance warnings, approval prompts, errors, or accessibility indicators.
- Avoid expensive full-screen blur, large animated filters, and continuous background animation.
- Respect reduced-motion preferences.

The host should validate or constrain CSS before applying it. A package stylesheet is presentation data, not a trusted extension point.

## 5. Image sizing and performance

Supply artwork close to its intended display dimensions. Use responsive variants when needed, compress raster images, avoid oversized transparent canvases, and lazy-load nonessential backgrounds/previews. Keep high-contrast artwork away from code, terminal output, and audit text. Avoid animating large full-panel images.

Set package size budgets after measuring initial assets in the actual Tauri application; do not invent universal limits before profiling.

## 6. Typography

Bundle fonts locally in WOFF2 where redistribution is permitted. Include font licenses and attribution. Include only required weights and character subsets. Provide system fallbacks. Keep code font selection under the editor's supported configuration. Do not use decorative display fonts for code, paths, diagnostics, or dense controls.

## 7. Naming and paths

Use lowercase kebab-case names and forward slashes. Examples:

- `assets/icons/audit-shield.svg`
- `assets/ornaments/knotwork-divider.svg`
- `assets/backgrounds/norse-mountains.webp`
- `assets/fonts/display-regular.woff2`

Avoid spaces, ambiguous abbreviations, absolute paths, and parent-directory traversal. Every manifest path must resolve within the package root.

## 8. Licensing and attribution

For every third-party asset, record the original creator, source URL/publication, license name and version, required attribution, modifications made, and whether redistribution/modification is permitted.

Do not assume an image found online is free to redistribute. Do not bundle fonts, illustrations, photographs, or icon sets without checking their licenses.

## 9. Theme-specific visual guidance

### Norse — Colored

Use restrained obsidian, charcoal, antique gold, bronze, and muted amber. Yggdrasil should be a functional visualization when used in the Explorer, not merely wallpaper. Avoid unrelated fantasy decoration that competes with code and navigation.

### Norse — Monochrome

Use black, charcoal, slate, silver, and ivory. Preserve hierarchy and semantic status cues through contrast, shape, labels, and patterns—not color alone.

Future Roman, Greek, and Bharat packages should document their own visual language without changing Scrinium's interaction or governance semantics.
