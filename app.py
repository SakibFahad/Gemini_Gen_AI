import streamlit as st

from PIL import Image
import re

from api_calling import note_generator,audio_transcription,quiz_generator

def clean_text_for_audio(raw_text):
    return re.sub(r'[#*]', '', raw_text)

st.title("Note Summary and Quiz Generator")

st.markdown("Upload upto 3 images to generate Note Summary and Quizzes")
st.divider()



with st.sidebar:
    st.header("Controls")
    images=st.file_uploader("Upload the photos of your notes",
                     type=["jpg","png","jpeg"],
                     accept_multiple_files=True
                     )
    
    pil_images=[]

    for img in images:
        pil_img=Image.open(img)
        pil_images.append(pil_img)

    if images:
        if(len(images)>3):
            st.warning("Please upload upto 3 images only.")

        else:
            st.subheader("Uploaded Images")
            col=st.columns(len(images))
            
            for i ,img in enumerate(images):
                col[i].image(img)
    
    selected_option=st.selectbox("Enter the difficulty of quiz",
                 ("Easy","Medium","Hard"),
                 index=None
                 )
    
    pressed=st.button("Click the button to initiate AI",type="primary")
    


if pressed:
    if not images:
        st.error("Please upload at least one image to generate Note Summary and Quizzes.")
    if not selected_option:
        st.error("Please select the difficulty of quiz to generate Note Summary and Quizzes.")

    if images and selected_option:
        with st.container(border=True):
            st.subheader("Note Summary")

            with st.spinner("Ai is writing your note"):
                generated_notes=note_generator(pil_images)
                st.markdown(generated_notes)


        with st.container(border=True):
            st.subheader("Audio transcription")
            with st.spinner("Ai is transcripting audio for you"):
                cleaned_text = clean_text_for_audio(generated_notes)
                audio_data = audio_transcription(cleaned_text)
                st.audio(audio_data, format="audio/mp3")

        with st.container(border=True):
            st.subheader(f"Quiz({selected_option}) Difficulty")
            with st.spinner("AI is generating quizzes"):
                quizzes=quiz_generator(pil_images,selected_option)
                st.markdown(quizzes)