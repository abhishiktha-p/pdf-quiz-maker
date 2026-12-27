import html
import random
import re
from pathlib import Path

import streamlit as st
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer

st.set_page_config(page_title="PDF Quiz Maker", page_icon="📝")
css = Path(__file__).with_name("style.css").read_text()
st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
st.title("Turn your notes into a quiz")


def build(text, count):
    text = re.sub(r"\s+", " ", text)
    sentences = [s for s in re.split(r"(?<=[.!?]) ", text) if 8 <= len(s.split()) <= 40]
    sentences = list(dict.fromkeys(sentences))
    if len(sentences) < 5:
        return None
    vec = TfidfVectorizer(stop_words="english", token_pattern=r"\b[A-Za-z]{4,}\b")
    matrix = vec.fit_transform(sentences)
    words = vec.get_feature_names_out()
    scores = matrix.sum(axis=1).A1 / [len(s.split()) ** 0.5 for s in sentences]
    ranked = scores.argsort()[::-1]
    summary = [sentences[i] for i in sorted(ranked[:5])]
    keywords = [words[i] for i in matrix.sum(axis=0).A1.argsort()[::-1][:60]]

    questions = []
    used = set()
    for i in ranked:
        row = matrix[i].toarray()[0]
        options = [words[j] for j in row.argsort()[::-1] if row[j] and words[j] not in used]
        if not options:
            continue
        answer = options[0]
        others = [w for w in keywords if w != answer and w not in sentences[i].lower()]
        if len(others) < 3:
            continue
        used.add(answer)
        blank = re.sub(rf"\b{answer}\b", "_____", sentences[i], flags=re.I)
        choices = random.sample(others, 3) + [answer]
        random.shuffle(choices)
        questions.append((blank, choices, answer))
        if len(questions) == count:
            break
    return summary, questions


count = st.sidebar.slider("Number of questions", 3, 10, 5)
file = st.file_uploader("Upload a PDF", type="pdf")

if st.button("Make my quiz", type="primary", disabled=not file):
    text = "\n".join(p.extract_text() or "" for p in PdfReader(file).pages)
    result = build(text, count)
    if result:
        st.session_state.data = result
        st.session_state.run = st.session_state.get("run", 0) + 1
    else:
        st.session_state.pop("data", None)
        st.error("Not enough readable text. Try a longer, text-based PDF.")

if "data" in st.session_state:
    summary, questions = st.session_state.data
    st.subheader("Key sentences")
    for s in summary:
        st.markdown(f'<div class="note"><span>{html.escape(s)}</span></div>',
                    unsafe_allow_html=True)
    st.subheader("Fill in the blank")
    with st.form(f"quiz{st.session_state.run}"):
        picks = [
            st.radio(f"{i + 1}. {q}", choices, index=None,
                     key=f"{st.session_state.run}-{i}")
            for i, (q, choices, _) in enumerate(questions)
        ]
        done = st.form_submit_button("Check answers")
    if done:
        score = 0
        for i, ((_, _, answer), pick) in enumerate(zip(questions, picks), 1):
            if pick == answer:
                score += 1
                st.success(f"{i}. Correct")
            else:
                st.error(f"{i}. Answer: {answer}")
        st.markdown(f'<div class="score">{score}/{len(questions)}</div>',
                    unsafe_allow_html=True)
