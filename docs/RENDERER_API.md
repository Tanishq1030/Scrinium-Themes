# Scrinium Renderer API

## 1. Purpose

A renderer is a host-implemented presentation capability that gives a Scrinium surface a specialized visual structure while preserving its normal behavior.

The Norse Yggdrasil Explorer is the first proposed example: directories are represented as branches and files as leaf-like nodes.

## 2. Trust boundary

Renderer implementations are part of Scrinium Core or a separately reviewed, trusted build artifact. They are not downloaded and executed from theme packages.

A manifest may request a renderer by identifier. Scrinium Core decides whether that identifier is supported and permitted.

Illustrative metadata only:

```json
{
  "renderer": {
    "explorer": "explorer.yggdrasil"
  }
}
```

The final manifest schema must define the actual field shape. Never load renderer code using a path, URL, dynamic import, or module name supplied by a theme.

## 3. Host responsibilities

Scrinium Core owns workspace discovery through its trusted filesystem/IPC path, containment and filtering rules, the normalized read-only tree view model, selection/open/expand/refresh behavior, governance for mutations, and renderer lifecycle/fallback.

The renderer must not call Tauri commands directly or implement its own filesystem access.

## 4. Renderer input model

Proposed normalized node:

```ts
type WorkspaceNode = {
  id: string;
  name: string;
  kind: "directory" | "file";
  relativePath: string;
  children?: WorkspaceNode[];
  hasChildren?: boolean;
  isExpanded?: boolean;
  isSelected?: boolean;
  isDirty?: boolean;
  languageId?: string;
};
```

A relative path is descriptive data, not authorization to read or write a file.

The host may provide constrained callbacks such as `onSelect(nodeId)`, `onOpen(nodeId)`, `onToggleExpanded(nodeId)`, and `onRequestRefresh()`.

Create, rename, and delete must go through host-owned commands and existing governance checks. The renderer may request an action through a constrained callback; it must not perform the operation itself. Final TypeScript types belong in Scrinium Core and must be versioned with this contract.

## 5. Yggdrasil Explorer behavior

- Workspace root: central trunk/root node.
- Directories: branches attached to their parent.
- Nested directories: subordinate branches.
- Files: leaf-like or compact file nodes.
- Expanded directory: child branches become visible.
- Collapsed directory: descendants are hidden from the rendered view.
- Selected file: clear, accessible selection treatment.
- Dirty file: visible dirty indicator.
- Keyboard navigation: preserve the standard Explorer's interaction model.

A static illustration is not a substitute for the filesystem tree. Every interactive node must correspond to real host-provided workspace data. Artwork may decorate the surface without impersonating interactive content.

## 6. Performance

Render only visible or expanded portions of large trees where possible. Use lazy child loading when supported, stable node identities, memoized subtrees, and virtualization where appropriate. Avoid rebuilding the full SVG tree for unrelated editor updates. Avoid continuous animation and expensive filters. Respect reduced-motion preferences and provide a conventional tree/list fallback.

Test with representative small, medium, and large workspaces in the Tauri application.

## 7. Accessibility

Support keyboard navigation and predictable focus. Expose tree/treeitem, expanded, selected, and level semantics. Provide text labels for all nodes. Ensure contrast for labels and focus indicators. Do not communicate errors or governance states by color alone. Respect reduced-motion preferences.

## 8. Failure behavior

If a renderer is unsupported, incompatible, or fails during initialization, Scrinium Core falls back to its standard Explorer. A renderer failure must never affect file access, save operations, audit decisions, terminal sessions, or governance enforcement.

## 9. Versioning

The renderer contract is versioned independently from theme package versions. Breaking changes to node data, callbacks, lifecycle, or accessibility requirements require a major API version increment. Packages may request only identifiers and API versions explicitly supported by the host.
