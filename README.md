# PDF Quiz Maker

An interactive Streamlit app that turns uploaded PDF notes into key takeaways and fill-in-the-blank quizzes with answer checking and score tracking.

## Features
- **PDF Text Extraction:** Upload text-based PDFs and extract their contents directly in the browser.
- **Key Sentences Summary:** Highlight core sentences from the document for quick revision.
- **Fill-in-the-Blank Quizzes:** Generate multiple-choice questions with a configurable question count (3 to 10) in the sidebar.
- **Interactive Grading:** Submit answers inside a form for per-question feedback and a final score readout.
- **Session Persistence:** Keep generated summaries and quiz runs intact across form submissions.

## Tech Stack
- **Framework:** Streamlit
- **Document Parsing:** pypdf
- **Text Ranking:** scikit-learn (TF-IDF)
- **Styling:** Custom CSS (`style.css`) with HTML escaping

## Getting Started
1. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the app:
   ```bash
   streamlit run app.py
   ```

## Project Structure
```text
pdf-quiz-maker/
├── app.py           # Streamlit app, text processing, and quiz UI
├── style.css        # Custom stylesheet for layout and states
├── requirements.txt # Python dependencies
└── README.md        # Project documentation
```

## Notes & Limitations
- Works best on text-based PDFs; scanned or image-only PDFs without embedded text may not have enough readable content.
- Distractors are drawn from extracted document terms rather than grammar- or context-aware language models, so occasional mismatches can appear.