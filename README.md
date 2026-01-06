# AI Agent

A coding agent that uses Google's Gemini API to analyze codebases, debug issues, and implement fixes. The agent can read files, list directories, execute Python code, and write files within a configured working directory.

## Setup

1. Install dependencies:
```bash
uv sync
```

2. Set your Gemini API key:
```bash
export GEMINI_API_KEY=your_api_key_here
```

Or create a `.env` file:
```
GEMINI_API_KEY=your_api_key_here
```

## Usage

Run the agent with a prompt describing what you want it to do:

```bash
python main.py "fix the bug in calculator.py"
```

Use `--verbose` to see detailed output:

```bash
python main.py "analyze the codebase" --verbose
```

## Configuration

Edit `src/ai_agent/config.py` to change:
- `WORKING_DIR`: The directory the agent operates in (default: `./examples/calculator`)
- `MAX_CHARS_TO_READ`: Maximum characters to read from files (default: 5000)
- `MAX_ITERS`: Maximum iterations for the agent loop (default: 20)

## Available Functions

The agent has access to these functions:
- `get_files_info`: List files and directories
- `get_file_content`: Read file contents
- `run_python_file`: Execute Python files
- `write_file`: Write or overwrite files

All operations are restricted to the working directory for security.

## Requirements

- Python >= 3.14
- Google Gemini API key

