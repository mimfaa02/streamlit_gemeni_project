import streamlit as st
from api_calling import note_generator, audio_transcription , quiz_generator
from PIL import Image


#tittle
st.title("Note Summary & Quiz Generator")
st.markdown("Upload upto 3 images to generate Note summary & Quizzes")
st.divider()

#sidebar
with st.sidebar:
    st.header("Controls")

    #image
    images = st.file_uploader("Upload the photos of your note",
                     type=['jpg','png','jpeg'],
                     accept_multiple_files=True)
    pil_image = []
    for img in images:
        pil_img = Image.open(img)
        pil_image.append(pil_img)

    if images:
        if len(images)>3:
            st.error("Upload at max 3 images")
        else:
            col = st.columns(len(images))

            st.subheader("Uploaded images")

            for i, img in enumerate(images):
                with col[i]:
                    st.image(img)

    #difficulty
    selected_option = st.selectbox("Enter the difficulty of your Quiz",
                                   ("Easy","Medium","Hard"),
                                   index = None)

    pressed = st.button("Click button to initialize AI",type="primary")

if pressed:
    if not images:
        st.error("You must upload 1 image")
    if not selected_option:
        st.error("You must select a option")
    if images and selected_option:

        #note
        with st.container(border = True):
            st.subheader("Your note")

            with st.spinner("AI is writing notes for you"):
                generated_note = (note_generator(pil_image))
                st.markdown(generated_note)
            

        #audio transcription
        with st.container(border = True):
            st.subheader("Audio transcription")

            with st.spinner("Ai is generating audio for you"):
                generated_note = generated_note.replace("#","")
                generated_note = generated_note.replace("*","")
                generated_note = generated_note.replace("-","")
                generated_note = generated_note.replace("","")


                audio_transcript = audio_transcription(generated_note)
                st.audio(audio_transcript)

        #quiz
        with st.container(border = True):
            st.subheader(f"Quiz ({selected_option}) Difficulty")

            with st.spinner("Ai is generating quiz for you"):
                quizzes = quiz_generator(pil_image,selected_option)
                st.markdown(quizzes)