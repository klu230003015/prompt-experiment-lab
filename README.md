# Prompt Experiment Lab

Prompt Experiment Lab is a lightweight Streamlit app for testing multiple prompt variants against the same task. It is designed to show prompt-engineering thinking, output comparison, and simple evaluation workflows.

## Why this project fits the role

- Demonstrates prompt engineering with structured prompt variants
- Shows practical use of ChatGPT/OpenAI workflows
- Helps teams compare outputs before using prompts in production
- Supports research and optimization through scoring and exports

## Features

- Compare three prompt variants side by side
- Run in live API mode or fallback demo mode
- Score outputs manually with a clear evaluation view
- Export experiment results to CSV

## Tech Stack

- Python
- Streamlit
- Pandas
- OpenAI Python SDK

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Set `OPENAI_API_KEY` for live generations. Optional variables: `OPENAI_MODEL`, `OPENAI_BASE_URL`.

## Portfolio talking points

- Built an internal prompt-testing workflow for comparing instruction styles
- Created a simple evaluation system for prompt quality and repeatable prompt iteration
- Designed for agency use cases including content generation, support, and research
