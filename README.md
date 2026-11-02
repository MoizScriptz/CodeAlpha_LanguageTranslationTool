# CodeAlpha_LanguageTranslationTool

A simple web UI for translating text between languages, built with Streamlit and
the Google Translate engine (via `deep-translator`), with optional text-to-speech
playback of the translated text.

## Features

- Enter text and pick a source language (or auto-detect) and a target language.
- Translate instantly using Google Translate.
- Copy-friendly display (`st.code` box with a built-in copy icon) and a download
  button for the translated text.
- Optional text-to-speech playback of the translation (via `gTTS`).

## Setup

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
streamlit run app.py
```

Then open the local URL Streamlit prints (usually http://localhost:8501).

## Tech stack

- **UI:** Streamlit
- **Translation:** `deep-translator` (Google Translate backend, no API key required)
- **Text-to-speech:** `gTTS`

## Project structure

```
CodeAlpha_LanguageTranslationTool/
├── app.py            # Streamlit app
├── requirements.txt
└── README.md
```
