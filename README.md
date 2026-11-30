# GPT Creative 🎨

GPT Creative is a family of creative tools built for ordinary ChatGPT conversations with a Python sandbox. You describe an idea, ChatGPT uses the tool to make it, and you get both a preview and a project you can bring back for another edit.

## Start with GPT Paint

[Download the GPT Paint chat kit](https://github.com/Minuteandone/GPT-paint/raw/refs/heads/main/downloads/GPT-paint-chat-kit.zip), attach the ZIP to a chat with Python enabled, and try this:

> Extract the kit, find moon-pool/moon-pool.gpaint, and open it with GPT Paint. Show me the painting. Then recolor the Copper minnow teal and return the revised PNG and editable project.

The kit includes the editor and examples. After upload, the core runs offline with Python 3.9+ and its standard library. Keep the editable project with your output so another conversation can resume the work.

## Tool catalog

| Tool | What you can make | Editable project | Sharing formats |
| --- | --- | --- | --- |
| [GPT Paint](https://github.com/Minuteandone/GPT-paint) | Layered raster illustrations, sprites, and rigged 2D animations | `.gpaint` | PNG, GIF, APNG, PNG sprite sheets |

The [machine-readable catalog](catalog.json) includes a pinned, reproducible kit and the current download for each tool. The implementation, releases, examples, and issue tracker live in the linked tool repository.

## Building for the family

- [Design and interoperability](docs/design.md) describes how tools run in chat, preserve editable work, and exchange files.
- [Contributor guide](CONTRIBUTING.md) covers packaging, documentation, and testing a catalog entry.
