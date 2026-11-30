# Designing for a conversation

A typical session has four steps. The user describes a result, the model makes an edit, the model inspects what happened, and the user decides what to change next. A tool earns its place in the family by making that loop work in a fresh chat.

| Principle | What it means for a tool author |
| --- | --- |
| Sandbox compatibility | Provide a headless local entry point. Prefer the Python standard library for the core. Document any required dependencies, their versions, and how to supply them offline. Optional accelerators should have an explicit fallback. |
| Editable work | Save meaningful structure such as named parts, layers, tracks, or parameters in a versioned native project. Reopen that project in a new process and revise a specific part. Return a preview alongside it. |
| Reproducibility | Make random seeds controllable. Record relevant settings, input assets, and a release or commit identifier. Document any variation across platforms or optional backends. |
| Inspection | Expose compact structured answers to questions an artist would ask. For paint, occupied bounds and layer names help a model locate an eye. Pair numerical inspection with a human-readable preview. |
| Small, discoverable interfaces | Give operations stable names, documented arguments, and useful errors. Provide a command list or short API reference that fits in a chat. |
| Practical resource use | Start examples at a size suitable for a CPU sandbox. Document memory or duration limits, and provide inexpensive previews for larger jobs. |

## Exchanging work

Each tool owns its editable format and publishes its reader and writer versions. Use a widely supported exchange format for each medium. List import and export support separately so a model can check a handoff before trying it. Include the original project whenever downstream edits might need its structure.

Document the details that affect interpretation. For images, specify dimensions, coordinate origin and alpha handling. For timed media, specify time units, frame durations or sample rate as applicable. Keep referenced assets in the handoff using relative paths. Include seeds, tool revisions, and settings when the recipient needs to reproduce an export.

For example, GPT Paint can export an RGBA PNG sprite sheet. A handoff can contain the PNG, the source .gpaint project, and a short JSON description of cell dimensions, frame order, and durations in milliseconds. That JSON is a suggested sidecar an author can supply. The PNG alone does not carry the animation timeline.
