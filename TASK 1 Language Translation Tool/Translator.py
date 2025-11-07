import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import tempfile
import base64

# Page Setup
st.set_page_config(page_title="Language Translation Tool", page_icon="🌍", layout="centered")
st.title("🌍 Language Translation Tool")

# --- User Input ---
st.write("### Enter text to translate:")
user_text = st.text_area("Text", height=70, placeholder="Type something to translate...")

# --- Get Supported Languages from an Instance ---
translator_instance = GoogleTranslator(source='auto', target='english')
langs = translator_instance.get_supported_languages(as_dict=True)
language_names = list(langs.keys())

# --- Language Selection ---
source_lang = st.selectbox("Select Source Language", language_names, index=language_names.index("english"))
target_lang = st.selectbox("Select Target Language", language_names, index=language_names.index("urdu"))

# --- Translate Button ---
if st.button("Translate"):
    if user_text.strip():
        translated_text = GoogleTranslator(source=source_lang, target=target_lang).translate(user_text)
        st.success("✅ Translation Successful!")
        st.write("### Translated Text:")
        st.text_area("Output", translated_text, height=150)

        # --- Copy View ---
        st.code(translated_text, language='')

        # --- Text to Speech ---
        if st.button("🔊 Play Translation"):
            try:
                tts = gTTS(translated_text, lang=langs[target_lang])
                with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as temp_file:
                    tts.save(temp_file.name)
                    audio_file = open(temp_file.name, "rb").read()
                    audio_bytes = base64.b64encode(audio_file).decode()
                    audio_html = f"""
                    <audio controls>
                        <source src="data:audio/mp3;base64,{audio_bytes}" type="audio/mp3">
                    </audio>
                    """
                    st.markdown(audio_html, unsafe_allow_html=True)
            except Exception as e:
                st.error(f"Text-to-Speech failed: {e}")
    else:
        st.warning("⚠️ Please enter text before translating.")
