# Contributing

Thank you for contributing to Scrinium Themes. Contributions should improve visual quality while preserving Scrinium's security boundary, accessibility, and performance.

## Before contributing

1. Read the [Architecture](docs/ARCHITECTURE.md), [Theme API](docs/THEME_API.md), [Renderer API](docs/RENDERER_API.md), and [Asset guidelines](docs/ASSET_GUIDELINES.md).
2. Check the package manifest and compatibility requirements.
3. Open an issue or discussion before substantial changes to package structure or public APIs.

## Principles

- Keep packages declarative wherever possible.
- Do not add arbitrary executable scripts or modules to theme packages.
- Do not introduce filesystem, process, network, shell, or Tauri IPC access from theme assets.
- Preserve the meaning of semantic states such as ready, approval-required, warning, and blocked.
- Include license and attribution information for third-party assets.
- Renderer capabilities must be implemented and allowlisted by Scrinium Core.

## Adding or changing a theme

Include, as applicable:

- A valid `manifest.json` conforming to the current schema.
- Semantic design tokens using the supported vocabulary.
- All referenced assets, with paths relative to the package root.
- Variant metadata and previews.
- License and attribution notices for bundled fonts, artwork, and icon sets.
- Updated documentation when public contracts change.

## Quality checklist

- [ ] Manifest parses and validates against the current schema.
- [ ] Every referenced asset exists and remains inside the package directory.
- [ ] SVGs contain no scripts, event handlers, embedded HTML, or external references.
- [ ] Fonts and artwork have documented redistribution rights.
- [ ] Text and controls remain legible at normal IDE sizes.
- [ ] Statuses are distinguishable without relying on color alone.
- [ ] Motion is restrained and respects reduced-motion preferences.
- [ ] Artwork does not obscure code, terminal output, or audit information.
- [ ] No secrets, credentials, personal data, or build artifacts are committed.

## Pull requests

Describe what changed, why, affected package/API versions, validation performed, and asset sources/licenses. Include screenshots for visible UI changes. Changes to schemas or public APIs require documentation and a compatibility note. Prefer additive changes; breaking changes require a major API version increment and migration guidance.

## Security reports

Do not publish exploitable details in a public issue. Use the repository owner's private security-reporting channel where available. Contributions must never weaken Scrinium Core's security boundary.
