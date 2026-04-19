from google import genai
from dotenv import load_dotenv
import os
from gtts import gTTS
import io,re
import streamlit as st




load_dotenv()

my_api_key=os.getenv("GEMINI_API_KEY")

client=genai.Client(api_key=my_api_key)


#notegenerator
def note_generator(images):

    prompt="""Summarize the picture in note at max 100 words,
    make sure to add necessary markdown to differentiate different section"""
    response=client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images,prompt]
        )
    return response.text

def audio_transcription(text):
    clean_text = re.sub(r'[#*]', '', text)
    speech = gTTS(clean_text, lang='en', slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    audio_buffer.seek(0)
    return audio_buffer

def quiz_generator(image,difficulty):
    prompt="""Generate 5 quizes based on the {difficulty}.
    Make sure to add markdown to differentiate to options"""
    response=client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[image,prompt]
        )
    return response.text