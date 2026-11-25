from dotenv import load_dotenv
import os

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
import os
import re
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="ImagiLearn",
    page_icon="📚",
    layout="centered"
)

# Application heading
st.title("📚 ImagiLearn")
st.subheader("Dynamic Story-Based Learning System")
st.write(
    "Learn educational concepts through interesting "
    "AI-generated stories!"
)

# Load education dataset
DATASET_PATH = Path(__file__).parent / "education_terms.txt"


def load_terms():
    if not DATASET_PATH.exists():
        return []

    content = DATASET_PATH.read_text(encoding="utf-8")

    terms = []

    for line in content.splitlines():
        line = line.strip()

        if line.startswith("- "):
            term = line[2:].strip()

            if term and term not in terms:
                terms.append(term)

    return terms


# Get dataset terms
terms = load_terms()

if not terms:
    st.error("Education dataset not found or empty.")
    st.stop()

st.success(f"Dataset loaded successfully: {len(terms)} terms")

st.divider()

# User inputs
st.header("Create Your Educational Story")

selected_terms = st.multiselect(
    "Select exactly 3 educational terms",
    options=terms,
    max_selections=3,
    placeholder="Choose three terms"
)

genre = st.selectbox(
    "Select Story Genre",
    [
        "Adventure",
        "Mystery",
        "Fantasy",
        "Science Fiction",
        "Comedy",
        "Friendship",
        "Inspirational"
    ]
)

word_count = st.slider(
    "Select Required Word Count",
    100,
    1000,
    300,
    50
)

audience = st.selectbox(
    "Select Target Audience",
    [
        "Young learners (6-10)",
        "Students (11-14)",
        "General learners"
    ]
)

# Generate story button
if st.button("✨ Generate My Story", type="primary"):

    if len(selected_terms) != 3:
        st.warning("Please select exactly 3 terms.")
        st.stop()

    api_key = GROQ_API_KEY

    if not api_key:
        st.error("Groq API key is missing. Check your .env file.")
        st.stop()

    prompt = f"""
    You are an expert educational storyteller.

    Create an interesting educational story.

    Educational terms:
    {", ".join(selected_terms)}

    Genre: {genre}

    Required word count: approximately {word_count}

    Target audience: {audience}

    Instructions:
    1. Include all three educational terms.
    2. Explain the terms naturally in the story.
    3. Use simple language.
    4. Create interesting characters and events.
    5. Make the story educational and entertaining.
    6. Keep the story age appropriate.
    7. Add a final section called What We Learned.
    8. Aim for the requested story word count.
    """

    try:
        with st.spinner("AI is generating your story..."):
            client = Groq(api_key=api_key)

            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a creative educational storyteller."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                max_tokens=2500
            )

        story = response.choices[0].message.content

        st.divider()
        st.header("📖 Your Generated Story")
        st.markdown(story)

        # Keep your remaining story code here

    except Exception as e:
        st.error("Story generation failed.")
        st.caption(str(e))