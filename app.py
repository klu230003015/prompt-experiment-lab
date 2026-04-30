import os
from datetime import datetime

import pandas as pd
import streamlit as st

try:
    from openai import OpenAI
except ImportError:  # pragma: no cover
    OpenAI = None


st.set_page_config(page_title="Prompt Experiment Lab", page_icon="🧪", layout="wide")


def build_client():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or OpenAI is None:
        return None
    base_url = os.getenv("OPENAI_BASE_URL")
    kwargs = {"api_key": api_key}
    if base_url:
        kwargs["base_url"] = base_url
    return OpenAI(**kwargs)


def run_prompt(client, model, system_prompt, user_task):
    if client is None:
        return (
            "Demo mode output\n\n"
            f"System prompt focus: {system_prompt[:140]}\n\n"
            f"User task: {user_task[:220]}\n\n"
            "Suggested improvement: tighten the audience, output format, and success criteria."
        )

    response = client.chat.completions.create(
        model=model,
        temperature=0.7,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_task},
        ],
    )
    return response.choices[0].message.content


st.title("Prompt Experiment Lab")
st.caption("Compare prompt variants, collect outputs, and decide which instructions perform best.")

with st.sidebar:
    st.subheader("Session")
    model = st.text_input("Model", value=os.getenv("OPENAI_MODEL", "gpt-4o-mini"))
    audience = st.selectbox(
        "Primary use case",
        [
            "Marketing content",
            "Research summary",
            "Customer support",
            "Internal automation",
            "General assistant",
        ],
    )
    st.info(
        "Add `OPENAI_API_KEY` to use a live model. Without it, the app runs in a portfolio-friendly demo mode."
    )

default_task = (
    "Create a short Instagram caption and 3 hook options for a sustainable skincare brand launching a vitamin C serum."
)
task = st.text_area("Task to test", value=default_task, height=120)

base_prompts = [
    "You are a careful AI assistant. Answer clearly and stay concise.",
    (
        "You are a senior content strategist for a creative agency. Ask yourself what the audience wants, "
        "then produce polished, conversion-aware copy with a confident tone."
    ),
    (
        "You are an AI prompt specialist optimizing for measurable output quality. Structure the response with "
        "headline options, final copy, and a short rationale."
    ),
]

st.subheader("Prompt Variants")
columns = st.columns(3)
edited_prompts = []
for idx, col in enumerate(columns):
    with col:
        edited_prompts.append(
            st.text_area(
                f"Variant {idx + 1}",
                value=base_prompts[idx],
                height=180,
                key=f"variant_{idx}",
            )
        )

client = build_client()

if st.button("Run Comparison", type="primary"):
    results = []
    for idx, prompt in enumerate(edited_prompts, start=1):
        output = run_prompt(client, model, prompt, task)
        results.append(
            {
                "variant": f"Variant {idx}",
                "audience": audience,
                "prompt": prompt,
                "output": output,
                "run_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
            }
        )

    st.session_state["results"] = results

results = st.session_state.get("results", [])

if results:
    st.subheader("Outputs")
    out_cols = st.columns(len(results))
    for col, result in zip(out_cols, results):
        with col:
            st.markdown(f"### {result['variant']}")
            st.code(result["prompt"], language="text")
            st.write(result["output"])
            score = st.slider(
                f"Score {result['variant']}",
                min_value=1,
                max_value=10,
                value=7,
                key=f"score_{result['variant']}",
            )
            result["score"] = score

    df = pd.DataFrame(results)[["variant", "audience", "score", "run_at"]]
    st.subheader("Evaluation Summary")
    st.dataframe(df, use_container_width=True)
    winner = max(results, key=lambda row: row.get("score", 0))
    st.success(f"Best current prompt: {winner['variant']} with score {winner.get('score', 0)}/10")

    export_df = pd.DataFrame(results)
    st.download_button(
        "Download Results CSV",
        data=export_df.to_csv(index=False).encode("utf-8"),
        file_name="prompt_experiment_results.csv",
        mime="text/csv",
    )
