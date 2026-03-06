# Learning Strands Agent

This repository is my learning sandbox for building and exploring agents using the **Strands** framework.

I am using this project to:
- Understand how Strands agents are structured
- Connect models (OpenAI, Gemini)
- Add and test tools (calculator, file read, shell, browser)
- Run multi-turn conversations
- Debug real integration issues while learning

## Project Goal

Build a simple local assistant (`Jarvis`) that can:
- Chat in the terminal
- Use tools when needed
- Open and interact with browser pages through the Strands browser tool

## Current Agent

Main file: `src/simple_agent.py`

Current setup includes:
- `Agent` from `strands.agent`
- `OpenAIModel` (`gpt-4.1`)
- Tools:
  - `calculator`
  - `file_read`
  - `shell`
  - local Chromium browser tool

## Environment Setup

This project is run with Conda environment: `strands_env`.

```bash
conda activate strands_env
```

Install dependencies (if needed):

```bash
pip install -r requirements.txt
```

Create a `.env` file with required keys:

```env
OPENAI_API_KEY=your_openai_api_key
GEMINI_API_KEY=your_gemini_api_key
```

## Run the Agent

From project root:

```bash
conda activate strands_env
python -m src.simple_agent
```

Type messages in terminal.  
Use `q`, `quit`, or `exit` to stop.

## Notes From My Debugging

- If you see API key errors (`Bad Request` / invalid key), verify `.env` and key value.
- Earlier I hit an OpenAI Responses API formatting issue (`input_text` vs `output_text`) during multi-turn flow.  
  Current code uses `OpenAIModel` to avoid that issue.
- If browser tool fails to open Gmail because Chrome profile is in use, use a dedicated automation profile directory (already configured in code).

## Learning Focus Areas

- Prompt + system instruction design
- Tool-calling behavior
- Browser automation reliability
- Conversation memory handling
- Error handling and recovery patterns

## Next Experiments

- Add streaming output in terminal
- Add better response printing and tool-result formatting
- Try Gemini model path as an alternative backend
- Add logging for easier debugging
- Add tests for basic agent loop behavior

---

This repo is intentionally simple and iterative: it is for practice, debugging, and understanding agent behavior step by step.
