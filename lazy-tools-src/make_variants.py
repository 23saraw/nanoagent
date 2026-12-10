"""Make the lazy tool loading variants: harnesses/pi-{eager,lazy}-{5,10,20,50}/, each a copy of tool_server.py and a
harness.yaml. Run from the top of the repo after any edit to tool_server.py, then `git add harnesses`.
Each variant folder must hold its own copy of the server: a variant's ./ paths name files in its own folder only."""

import shutil
from pathlib import Path

SOURCE = Path(__file__).with_name("tool_server.py")
PROMPTS = {
    "eager": "You also have extra tools from the `tools` MCP server. Use one when it does a step more reliably than writing code yourself.",
    "lazy": "You also have extra tools from the `tools` MCP server, listed in the description of its load_tool tool. To use one, "
    "first load it with load_tool to see its parameters, then run it with call_tool. Use one when it does a step more reliably "
    "than writing code yourself.",
}

for mode, prompt in PROMPTS.items():
    for n in (5, 10, 20, 50):
        folder = Path("harnesses") / f"pi-{mode}-{n}"
        folder.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(SOURCE, folder / "tool_server.py")
        (folder / "harness.yaml").write_text(
            f"# Lazy tool loading experiment: pi with {n} extra tools offered {"lazily" if mode == "lazy" else "eagerly"} (see tool_server.py's docstring).\n"
            "base: pi\n"
            f"system_prompt: {prompt}\n"
            "mcp_servers:\n"
            f"  tools: {{command: python3, args: [./tool_server.py, --mode, {mode}, --n, '{n}']}}\n",
            encoding="utf-8",
        )
        print("wrote", folder)
