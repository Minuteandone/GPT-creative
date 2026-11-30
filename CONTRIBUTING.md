# Adding a tool to GPT Creative

Develop and test the tool in its own repository. Add it to this hub when someone can download an actual kit and complete a creative task in a fresh chat.

## Package the chat kit

1. Publish a ZIP in the tool repository or as a release asset. Use a recognizable filename such as TOOL-chat-kit.zip.
2. Include the runtime code, a short README, a compact model-facing guide such as AGENTS.md, and at least one editable example. Identify the working directory and entry point immediately after extraction.
3. Document the supported Python version, dependencies, and an offline verification command. Show a copyable first prompt and the filenames a successful run produces.
4. Document native project versions, supported imports and exports, units and conventions, and any lossy conversions. Explain how to inspect, revise, save, and reopen an example.

## Verify a release

Test the published ZIP in a clean directory with networking disabled or unavailable. Exercise the normal entry point, inspect a result, save a project, reopen it in a new process, change one named component, and export a preview. Test the dependency-free path separately when the tool provides one. Record the tested release or full commit SHA.

## Register it

Update the README table and append an entry to catalog.json. Use GPT Paint as the field-level example. Keep ids stable and lowercase. List core requirements separately from optional packages. Use current_kit for the moving user download and tested_kit for a URL pinned to the tested revision. When a kit moves or a new release is verified, update both the catalog and any affected quick start.

Run `python3 -S scripts/check_catalog.py` from the checkout. CI runs the same structural check. Verify external downloads and example behavior separately when registering or changing a kit.
