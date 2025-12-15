from google import genai 
from google.genai import types
import streamlit as st

st.title("AUDIFY")

def answer(audio):
    audio_bytes = audio.read()

    client = genai.Client(api_key="........")
    response = client.models.generate_content(
    model="gemini-2.5-flash" , 
    contents=[
            'Describe this audio clip' , 
            types.Part.from_bytes(
                data = audio_bytes,
                mime_type = "audio/wav" , 
            )
    ]
    )
    return response

audio_file = st.file_uploader("Upload an audio file" , type=['mp3','wav','m4a'])
if st.button("Transcribe"):
    if audio_file:
        with st.spinner("Processing your track.....almost there⌛"):
            result = answer(audio_file)
            st.write(result.text)
    else:
        st.warning("⚠️ File error: Unable to retrive the file. Re-upload needed.")