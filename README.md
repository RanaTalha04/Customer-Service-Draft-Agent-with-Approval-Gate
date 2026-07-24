# Customer Service Draft Agent

A small prototype for generating customer-service reply drafts with a human approval gate. The agent takes a buyer message and order context, uses a local LLM through Ollama to draft a response, and pauses for manual approval before anything is considered "sent."

## What this project does

This project demonstrates a safe draft-first workflow for customer support:

- Accepts a buyer message and optional order context
- Classifies the issue type (for example: damaged item, late shipping, wrong item, or general question)
- Generates a professional draft reply using a local language model
- Requires a human to approve or reject the draft before the output is treated as sent

The approval step is intentionally enforced in the application flow, so the model never directly marks a response as sent.

## Project structure

- main.py: CLI entry point for interactive use
- src/draft_agent.py: LLM-based drafting logic
- src/approval.py: approval gate and simulated send action
- src/prompts.py: system prompt governing the draft agent
- src/schema.py: structured response model
- tests/test_cases.py: example buyer scenarios used for testing

## Prerequisites

- Python 3.14+
- Ollama installed and running locally
- A local model available in Ollama (for example, llama3.2:3b)

## Setup

1. Create and activate a virtual environment if desired.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Start Ollama locally and pull a model if needed:

   ```bash
   ollama serve
   ollama pull llama3.2:3b
   ```

4. Configure your environment variables. A simple .env file can look like this:

   ```env
   OLLAMA_MODEL=llama3.2:3b
   OLLAMA_BASE_URL=http://localhost:11434
   ```

## Usage

Run the interactive CLI:

```bash
python main.py
```

You will be prompted to enter:

- the buyer's message
- optional order details such as item, order date, price, and notes

After the draft is generated, you will be asked to approve or reject it.

## Example scenarios

The repository includes four sample scenarios in tests/test_cases.py:

- damaged item
- late shipping
- wrong item
- general question

## Notes

This is a prototype and not a production customer-support system. It is designed to show how a draft-first workflow can be built around a local LLM while keeping a human approval checkpoint in place.
