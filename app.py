import streamlit as st
import whisper
import os
from moviepy import VideoFileClip  # New import style for MoviePy 2.0+
from docx import Document
from fpdf import FPDF
import tempfile

st.set_page_config(page_title="Audio to Text")

# Initialize Whisper model
@st.cache_resource
def load_model():
    # Use "base" for a good balance of speed and accuracy
    return whisper.load_model("base")

model = load_model()

def transcribe_file(file_path, language=None):
    with st.spinner("Transcribing... This may take a few minutes."):
        result = model.transcribe(file_path, language=language)
    return result['text']

def save_as_docx(text, filename):
    doc = Document()
    doc.add_heading('Transcription', 0)
    doc.add_paragraph(text)
    doc.save(filename)
    return filename

def save_as_pdf(text, filename):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    # Clean text for PDF compatibility
    text = text.encode('latin-1', 'ignore').decode('latin-1')
    pdf.multi_cell(0, 10, text)
    pdf.output(filename)
    return filename

# UI Layout
st.title("🎙️ Audio & Video Transcriber")
st.write("Upload a file to convert speech to text.")

LANGUAGES = {"Auto-detect": None, "English": "en", "Filipino": "tl"}
language_choice = st.selectbox(
    "Language spoken in the file",
    list(LANGUAGES.keys()),
    help="Locking the language prevents Whisper from randomly switching scripts mid-transcription on mixed-language (e.g. Taglish) audio.",
)

uploaded_file = st.file_uploader("Choose a file", type=["mp3", "wav", "m4a", "aac", "mp4", "mov", "avi"])

if uploaded_file is not None:
    # Save uploaded file to a temporary location
    suffix = f".{uploaded_file.name.split('.')[-1]}"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp_file:
        tmp_file.write(uploaded_file.read())
        input_path = tmp_file.name

    processing_path = input_path

    # If it's a video, extract the audio using MoviePy 2.0 syntax
    if suffix.lower() in [".mp4", ".mov", ".avi"]:
        st.text("Processing video... extracting audio.")
        try:
            video = VideoFileClip(input_path)
            audio_path = input_path.replace(suffix, ".mp3")
            # In MoviePy 2.0, we access audio and write it like this:
            video.audio.write_audiofile(audio_path, logger=None)
            processing_path = audio_path
            video.close() # Important to close the file handle
        except Exception as e:
            st.error(f"Error processing video: {e}")

    # Transcription Button
    if st.button("Start Transcription"):
        try:
            transcript = transcribe_file(processing_path, language=LANGUAGES[language_choice])
            st.subheader("Transcription Preview")
            st.write(transcript[:1000] + ("..." if len(transcript) > 1000 else ""))

            # Export Options
            col1, col2 = st.columns(2)

            docx_file = "transcription.docx"
            save_as_docx(transcript, docx_file)
            with open(docx_file, "rb") as f:
                col1.download_button("Download as DOCX", f, file_name="transcription.docx")

            pdf_file = "transcription.pdf"
            save_as_pdf(transcript, pdf_file)
            with open(pdf_file, "rb") as f:
                col2.download_button("Download as PDF", f, file_name="transcription.pdf")
        except Exception as e:
            st.error(f"Transcription error: {e}")

    # Cleanup (Optional: uncomment if you want to delete temp files immediately)
    # if os.path.exists(input_path): os.remove(input_path)