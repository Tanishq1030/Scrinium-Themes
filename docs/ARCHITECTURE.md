# Scrinium Themes — Architecture

## 1. Purpose

Scrinium Themes is a separate repository for visual packages used by Scrinium IDE. It supports distinct design systems—Norse, Roman, Greek, and Bharat-inspired, for example—without hardcoding every theme's artwork and styling into the IDE.

This repository defines package conventions and integration contracts. Scrinium Core remains the trusted host and decides what a package is allowed to do.

## 2. Architectural boundary

```text
Scrinium IDE (trusted host)
├── Theme Manager
│   ├── discovers local packages
│   ├── validates manifests and assets
│   ├── checks API compatibility
│   └── applies and persists the selected variant
├── Core UI
│   ├── action bar, tabs, editor, audit, terminal
│   └── stable component and semantic-token contracts
└── Registered renderer capabilities
    └── optional host-owned implementations

Scrinium-Themes repository
└── Declarative theme packages
    ├── manifest and metadata
    ├── design tokens and scoped styles
    ├── fonts, icons, and artwork
    └── optional renderer identifier (not executable code)
```

The repository supplies data and assets. The host owns validation, loading, rendering, persistence, and privileged operations.

## 3. Responsibility split

### Scrinium Core owns

- Workspace discovery and filesystem access.
- File reads, writes, renames, and deletes.
- Tauri commands and IPC.
- Layer-1 and Layer-2 governance, approvals, and audit records.
- Monaco lifecycle and editor behavior.
- Theme discovery, validation, compatibility checks, and asset loading.
- Implementations and allowlists for custom renderer capabilities.

### Theme packages own

- Theme identity, version, description, author, and license metadata.
- Semantic colors, typography, and supported presentation tokens.
- Scoped CSS and local assets.
- Variant metadata and previews.
- Optional identifiers requesting renderer capabilities already implemented by the host.

A theme must not replace application logic, filesystem authority, governance policy, or IPC.

## 4. Package model

Each package has a root manifest and package-relative assets. Variants share package identity and compatibility declarations.

Illustrative Norse layout:

```text
packages/norse/
├── manifest.json
├── themes/
│   ├── colored/
│   │   ├── tokens.json
│   │   └── theme.css
│   └── monochrome/
│       ├── tokens.json
│       └── theme.css
├── assets/
│   ├── branding/
│   ├── icons/
│   ├── ornaments/
│   ├── backgrounds/
│   └── fonts/
└── previews/
```

The final manifest schema is authoritative for required fields and paths.

## 5. Loading lifecycle

A compatible Theme Manager should:

1. Discover packages only in configured local package locations.
2. Parse manifests as data and validate them against the supported schema.
3. Check identity, version, compatibility, variants, and asset references.
4. Reject traversal paths, unsupported file types, malformed metadata, and invalid references.
5. Sanitize SVGs and restrict CSS and font loading to package-local resources.
6. Resolve renderer identifiers against a host-owned allowlist.
7. Apply tokens and assets through supported host mechanisms.
8. Persist the selected package and variant through Scrinium settings.
9. Fall back to the built-in safe theme if validation or loading fails.

Theme switching must not alter open file contents, workspace state, audit history, or approval state.

## 6. Renderer strategy

Most themes should reuse Scrinium's shared component layout with different tokens and assets.

Some identities need specialized structure. The Norse theme may request a tree-shaped Explorer. Such a renderer is implemented and shipped by Scrinium Core, then selected by a declarative identifier in the manifest.

Theme packages do not ship arbitrary React components or JavaScript for the IDE to execute. The host validates the requested identifier and falls back to the standard Explorer if unavailable. A renderer receives a constrained view model and callbacks—not filesystem handles, policy objects, unrestricted IPC, or direct Tauri access. See [Renderer API](RENDERER_API.md).

## 7. Security model

Theme packages are untrusted data, including packages sourced from this repository.

- No theme-provided JavaScript, WASM, native libraries, or shell commands are executed.
- No theme can invoke Tauri commands or access the filesystem directly.
- No remote scripts, stylesheets, images, or fonts are loaded.
- Asset paths are resolved within the package root and checked against traversal.
- SVGs are sanitized; scripts, event attributes, embedded HTML, and external references are rejected.
- CSS is scoped to the theme host and limited to supported presentation features.
- Renderer capabilities are implemented and allowlisted by Scrinium Core.
- Theme failures must not affect file operations or governance decisions.

Checksums and signatures can help verify package integrity, but do not make executable content safe. The initial design avoids executing package code.

## 8. Performance principles

- Prefer CSS variables, static SVG, and optimized raster artwork.
- Avoid WebGL, perpetual animation loops, and particle effects for ordinary decoration.
- Use transitions sparingly and honor reduced-motion preferences.
- Lazy-load nonessential artwork.
- Keep editor text contrast independent of decorative backgrounds.
- For large workspace trees, render visible/expanded portions and consider virtualization.
- Avoid rebuilding the entire tree on cursor movement or unrelated editor updates.

Measure performance in the actual Tauri application, not only in a browser mockup.

## 9. Versioning

The Theme API version is independent of Scrinium's application version and each package's semantic version. Patch releases contain compatible fixes; minor releases add optional capabilities with safe fallbacks; major releases introduce breaking manifest, token, or renderer-contract changes.

Packages declare supported API compatibility. Scrinium Core rejects incompatible packages cleanly and retains a working fallback.

## 10. Initial implementation scope

The first implementation should support manifest parsing, local package discovery, schema validation, one package with colored and monochrome variants, semantic tokens, local styles/assets, selection and persistence, and safe fallback.

A host-implemented, allowlisted Yggdrasil Explorer renderer can follow once Scrinium's existing Explorer and filesystem model have been inspected. A remote marketplace, automatic downloads, arbitrary third-party renderers, and a public executable extension SDK are future work.
