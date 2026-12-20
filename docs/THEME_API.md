# Scrinium Theme API

## 1. Scope and status

The Theme API describes how a declarative package provides identity, compatibility metadata, variants, semantic design tokens, and local assets to Scrinium IDE.

This is a proposed v1 contract. The JSON Schema in `schema/theme-manifest.schema.json` will be authoritative once implemented. Before freezing v1, reconcile this proposal with Scrinium's existing `src/theme.ts`, CSS, Monaco configuration, and settings persistence.

## 2. Package identity

A package should declare a stable lowercase identifier, display name, description, semantic package version, author/maintainer, license and required notices, Theme API compatibility, and one or more variants.

Keep package identifiers stable after publication. Display names may change without changing the identifier.

## 3. Variants

The initial Norse package plans two variants:

- `colored`: obsidian, charcoal, antique gold, bronze, and muted amber.
- `monochrome`: black, charcoal, slate, silver, and ivory.

Variants are presentation choices only. They must not change filesystem behavior, governance policy, keyboard shortcuts, editor semantics, or IPC behavior. Each variant may reference its own token file, stylesheet, preview, and assets. Paths are relative to the package root.

## 4. Semantic design tokens

Themes should define semantic roles rather than hardcoding colors per component. Proposed groups:

**Surfaces:** `surface.canvas`, `surface.panel`, `surface.panelRaised`, `surface.editor`, `surface.overlay`.

**Text:** `text.primary`, `text.secondary`, `text.muted`, `text.inverse`.

**Borders and accents:** `border.subtle`, `border.default`, `border.strong`, `accent.primary`, `accent.secondary`, `focus.ring`.

**Status:** `status.ready`, `status.approval`, `status.warning`, `status.blocked`, `status.info`.

**Typography and shape:** `font.ui`, `font.editor`, `font.display`, `radius.small`, `radius.medium`, `radius.large`.

This vocabulary is a proposal. Map it deliberately to Scrinium's existing tokens before implementation; do not silently break existing names.

## 5. Monaco integration

A package may provide a supported Monaco color-theme definition or a mapping to a host-defined editor theme. Scrinium Core registers and applies it.

Editor foreground, background, selection, cursor, line numbers, diagnostics, and syntax tokens must remain readable. Decorative artwork must never cover code text or intercept editor input.

## 6. Asset references

Asset references must be package-relative, use forward slashes, and remain inside the package root. Examples:

- `assets/icons/audit-shield.svg`
- `assets/ornaments/knotwork-divider.svg`
- `assets/backgrounds/editor-watermark.webp`
- `themes/colored/tokens.json`

Absolute paths, drive-letter paths, URL schemes, remote URLs, and parent-directory traversal are invalid. The host validates every referenced path before loading it. See [Asset guidelines](ASSET_GUIDELINES.md).

## 7. Optional renderer request

A manifest may request a renderer capability by stable identifier, for example `explorer.yggdrasil`. This identifier is a request, not code. Scrinium Core checks it against its supported renderer registry and compatibility rules. If unavailable, the host uses the standard Explorer.

Packages must not specify JavaScript modules, URLs, dynamic imports, arbitrary component names, or executable entry points. See [Renderer API](RENDERER_API.md).

## 8. Loading and fallback

The host validates a package before applying it. Invalid or incompatible packages must not partially replace the active theme. If an optional asset is missing, the host may use a documented fallback. If required metadata or assets are invalid, reject the package and retain the current or built-in theme.

Theme changes must not mutate open file contents, workspace state, audit history, or approval state.

## 9. Compatibility

Packages declare the Theme API compatibility they target. Scrinium Core must not assume a package targeting a newer major API is compatible. New optional tokens should have host defaults. Breaking token or renderer changes require a major API version increment and migration notes.
