# Scrinium Themes

An independent collection of visual theme packages for [Scrinium IDE](https://github.com/Tanishq1030).

The project separates visual identity from Scrinium's editor, filesystem, IPC, terminal, and governance implementation. The first package is **Norse — Yggdrasil**, planned in colored and monochrome variants. Roman, Greek, and Bharat-inspired packages may follow.

> **Status:** Early specification. The API and package format are proposals until implemented and tested in Scrinium.

## Principles

- **Local-first:** installed themes work offline.
- **Core owns behavior:** Scrinium Core retains filesystem, IPC, terminal, editor, and governance authority.
- **Declarative by default:** packages provide metadata, tokens, styles, and assets—not arbitrary executable code.
- **Safe by default:** themes receive no privileged filesystem, process, network, or Tauri access.
- **Accessible and efficient:** preserve contrast, keyboard use, reduced-motion preferences, and responsive performance.

## Planned packages

| Package | Visual direction | Variants | Status |
| --- | --- | --- | --- |
| `norse` | Yggdrasil / Norse mythology | Colored, Monochrome | First |
| `roman` | Roman architecture and engineering | Colored, Monochrome | Planned |
| `greek` | Greek architecture and geometry | Colored, Monochrome | Planned |
| `bharat` | Indian mythology and historical design | Colored, Monochrome | Planned |

## Repository layout

```text
Scrinium-Themes/
├── docs/
├── schema/
├── packages/
├── tools/
├── README.md
├── CONTRIBUTING.md
└── LICENSE
```

Packages may contain a manifest, semantic tokens, scoped styles, fonts, icons, illustrations, and previews. A package may request a renderer capability by identifier, but renderer code must be implemented and trusted by Scrinium Core. See [Renderer API](docs/RENDERER_API.md).

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Theme API](docs/THEME_API.md)
- [Renderer API](docs/RENDERER_API.md)
- [Asset guidelines](docs/ASSET_GUIDELINES.md)
- [Contributing](CONTRIBUTING.md)

## Compatibility and installation

Scrinium Core discovers local packages, validates manifests and assets, checks API compatibility, applies variants, and provides safe fallback behavior. This repository does not install or execute themes. The initial integration uses validated local assets; a remote marketplace and third-party executable extensions are out of scope until the trust model is mature.

## Non-goals

- Replacing React, Monaco, Vite, or Tauri.
- Moving filesystem operations or governance decisions into themes.
- Executing arbitrary JavaScript, WASM, native code, or shell commands supplied by a theme.
- Requiring internet access to render an installed theme.

## Licensing

See [LICENSE](LICENSE). Individual fonts, illustrations, and bundled assets may have separate licenses and attribution requirements; each package must document them.
