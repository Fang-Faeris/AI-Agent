# AI Agent

This repository is the **Boot.dev Build an AI Agent** guided project. We are
building a command-line coding agent while learning Python, LLM integration,
tool calling, and agent architecture.

The agent accepts a coding task, uses a small set of predefined tools to inspect
and modify a project, and iterates until it considers the task complete or
cannot make further progress.

## What the agent does

The agent will:

1. Accept a coding task in natural language, for example: “Strings aren't
   splitting in my app, please fix it.”
2. Choose from a set of predefined functions to work on the task, such as:
   - Scan files in a directory
   - Read a file's contents
   - Overwrite a file's contents
   - Run a Python file with the Python interpreter
3. Review the results and choose its next action.
4. Repeat until it considers the task complete or reports that it could not
   complete the task.

## Project status

This repository currently contains the project outline. The CLI and agent
functions have not been implemented yet.

## Working on the project

Follow the current Boot.dev assignment rather than implementing later features
early. Before submitting an assignment, run `bootdev run`; submit with
`bootdev run -s` only if the run succeeds. Keep changes and commits focused on
the current assignment. Git commits and pushes require explicit approval.
