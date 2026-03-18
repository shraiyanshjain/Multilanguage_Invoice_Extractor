from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
from PIL import Image
import google.genai as genai
from google.genai import types

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def generate_response(input,image_data,prompt):
    response = client.models.generate_content(
        model="gemini-3.1-flash-lite-preview",
        contents=[
            input,
            types.Part.from_bytes(
                data=image_data,
                mime_type="image/jpeg",
            ),
            prompt]
    )
    return response.text
def image_processing(file):
    bytes_data = file.getvalue()
    return bytes_data


# Streamlit app
st.set_page_config(
    page_title="Multilanguage invoice extractor")

st.header("Multilanguage invoice extractor")

input = st.text_input("Enter your input",key="input")

with st.sidebar:
    st.title("Your Image")
    file = st.file_uploader("Upload a Image and type asking question",type=["jpg","png","jpeg"])

image = ""
if file is not None:
    image = Image.open(file)
    st.image(image,caption="Uploaded Image",use_column_width=True)

submit = st.button("Enter")

input_prompt = """
Hi,i know you are expert in invoices.Please tell me what i ask as input to you for invoice  which i uploaded. 
"""
if submit:
    image_data = image_processing(file)
    response = generate_response(input_prompt,image_data,input)
    st.subheader("The Response is..")
    st.write(response)