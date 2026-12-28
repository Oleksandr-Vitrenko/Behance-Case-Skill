# Bounded inspection

Use only inside an available, authorized Figma Plugin API runner. Follow the runner's required session, capability and skill setup. Replace the ID and cursor. These snippets read data only. Avoid reading every page.

```js
const root = await figma.getNodeByIdAsync("10:20")
if (!root || !("children" in root)) throw Error("Select an accessible container")
const start = 0
const children = root.children
const rows = children.slice(start, start + 40).map(n => ({
  id: n.id, name: n.name.slice(0, 90), type: n.type, visible: n.visible,
  w: Math.round(n.width), h: Math.round(n.height),
  children: "children" in n ? n.children.length : 0
}))
return {root: root.id, total: children.length, rows,
  next: start + rows.length < children.length ? start + rows.length : null}
```

Repeat only for remaining pages and groups containing screens. For a changed brand token, inspect the affected paint bindings on a short list.

```js
const ids = ["10:21", "10:22"]
const result = []
for (const id of ids.slice(0, 20)) {
  const n = await figma.getNodeByIdAsync(id)
  if (!n || !("fills" in n)) { result.push({id, state:"unavailable"}); continue }
  const paints = n.fills
  result.push({id, paints: paints === figma.mixed ? "mixed" :
    paints.slice(0, 4).map(p => ({type:p.type, variable:p.boundVariables?.color?.id,
      color:p.type === "SOLID" ? p.color : undefined}))})
}
return result
```

A matching paint alone cannot validate a screenshot. Confirm the active theme and inspect the rendered result. When a remote runner is unavailable use the same fields in a local export manifest and omit unknown values.

## Local inventory

Set revision to the verified source version if available. Example entries in the items array of screens.json:

```json
[
  {"id":"10:21","device":"mobile","placements":[{"block":"03","treatment":"phone"},{"block":"06","treatment":"phone-scene"}]},
  {"id":"10:22","device":"desktop","exclusion":"User requested mobile only"}
]
```

Run `python3 scripts/cache.py check "/private/work/case" --source project-alias --scope 10:20 --phones`. The phone option accepts phone, phone-scene or phone-detail. Compare the inventory to the original node count. A missing row cannot be detected from the manifest alone.
