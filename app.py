import io
import time

import streamlit as st
from deep_translator import GoogleTranslator
from deep_translator.exceptions import TooManyRequests
from gtts import gTTS

st.set_page_config(page_title="Language Translation Tool", page_icon="🌐", layout="centered")


def translate_with_retry(text: str, source: str, target: str, retries: int = 3) -> str:
    """Translate with a short exponential backoff to ride out transient rate limits."""
    last_error = None
    for attempt in range(retries):
        try:
            return GoogleTranslator(source=source, target=target).translate(text)
        except TooManyRequests as e:
            last_error = e
            if attempt < retries - 1:
                time.sleep(2 ** attempt)
    raise last_error

LANGUAGES = GoogleTranslator().get_supported_languages(as_dict=True)  # {name: code}
LANG_NAMES = sorted(LANGUAGES.keys())


def code_for(name: str) -> str:
    return LANGUAGES[name]


st.title("🌐 Language Translation Tool")
st.caption("Enter text, pick source & target languages, and translate instantly.")

col1, col2 = st.columns(2)
with col1:
    source_name = st.selectbox("Source language", options=["auto"] + LANG_NAMES, index=0)
with col2:
    default_target = LANG_NAMES.index("english") if "english" in LANG_NAMES else 0
    target_name = st.selectbox("Target language", options=LANG_NAMES, index=default_target)

source_text = st.text_area("Text to translate", height=160, placeholder="Type or paste text here...")

translate_clicked = st.button("Translate", type="primary", use_container_width=True)

if "translated_text" not in st.session_state:
    st.session_state.translated_text = ""

if translate_clicked:
    if not source_text.strip():
        st.warning("Please enter some text to translate.")
    else:
        source_code = "auto" if source_name == "auto" else code_for(source_name)
        target_code = code_for(target_name)
        try:
            translated = translate_with_retry(source_text, source_code, target_code)
            st.session_state.translated_text = translated
        except Exception as e:
            st.error(f"Translation failed: {e}")

if st.session_state.translated_text:
    st.subheader("Translated text")
    st.code(st.session_state.translated_text, language=None)

    col_a, col_b = st.columns(2)
    with col_a:
        st.download_button(
            "Download as .txt",
            data=st.session_state.translated_text,
            file_name="translation.txt",
            use_container_width=True,
        )
    with col_b:
        if st.button("🔊 Text-to-Speech", use_container_width=True):
            try:
                target_code = code_for(target_name)
                tts = gTTS(text=st.session_state.translated_text, lang=target_code)
                buf = io.BytesIO()
                tts.write_to_fp(buf)
                buf.seek(0)
                st.audio(buf, format="audio/mp3")
            except Exception as e:
                st.error(f"Text-to-speech failed (language may not be supported): {e}")

st.divider()
st.caption("Powered by Google Translate (via deep-translator) and gTTS.")
