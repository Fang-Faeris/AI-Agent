# AI Agent

A small command-line coding agent built as a learning project for people following Boot.dev’s **Build an AI Agent** course. It uses an OpenRouter model to inspect and update a sample Python project, run scripts, and iterate on tool results. I do not recommend installing and running it as anything more than just a test keeping it limited as it isn't a fully operational AI Agent with all the safty checks and systems in place.

## Features

- Iterative model/tool conversation, capped at 20 turns.
- Tools to list files, read files, write files, and run Python scripts in the configured calculator workspace.
- A sample calculator app with a JSON-formatted command-line result.
- Verbose mode for prompts, token usage, tool calls, and tool results.

## Technology

- Python 3.10+
- OpenAI Python SDK with the OpenRouter API
- `python-dotenv` for loading the API key from the environment
- `uv` for dependency and environment management; Ruff is included as a development tool

## Install

Install [uv](https://docs.astral.sh/uv/), then from the project root:

```bash
uv sync
```

Create a root `.env` file with your OpenRouter key:

```dotenv
OPENROUTER_API_KEY=your_openrouter_api_key
```

Keep this key private. `.env` is ignored by Git.

## Usage

Send a task or question to the agent:

```bash
uv run main.py "Explain how the calculator renders results to the console."
```

Add `--verbose` to display token usage and each tool call:

```bash
uv run main.py "Use run_python_file to run tests.py" --verbose
```

The agent makes live requests to OpenRouter; availability and free-model rate limits depend on the provider.

Run the sample calculator directly:

```bash
uv run calculator/main.py "3 + 7 * 2"
```

## Testing

Run the calculator’s `unittest` suite:

```bash
uv run python calculator/tests.py
```

For the current Boot.dev assignment checks, use:

```bash
bootdev run
```

Submit only after the checks pass:

```bash
bootdev run -s
```

The root-level `test_*.py` files are example scripts for the individual agent tools. In particular, `test_write_file.py` overwrites sample calculator files.

Keep course changes focused. Commit or push only with explicit approval.

## Project structure

```text
main.py                 CLI and bounded agent loop
call_function.py        Tool schemas, function map, and dispatcher
functions/              File listing, reading, writing, and Python execution
prompts.py              Agent system prompt
config.py               Workspace and runtime limits
calculator/             Sample calculator app and its tests
test_*.py               Agent-tool demonstration scripts
pyproject.toml          Project metadata and dependencies
uv.lock                 Locked dependency versions
```
