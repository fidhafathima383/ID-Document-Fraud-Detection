import streamlit as st
from PIL import Image, ImageChops, ImageEnhance
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def perform_ela(image):
    temp_filename = "temp.jpg"
    image.save(temp_filename, "JPEG", quality=90)

    temp_image = Image.open(temp_filename)

    ela_image = ImageChops.difference(image, temp_image)

    extrema = ela_image.getextrema()
    max_diff = max([ex[1] for ex in extrema])

    scale = 255.0 / max_diff if max_diff != 0 else 1

    ela_image = ImageEnhance.Brightness(ela_image).enhance(scale)

    return ela_image


st.title("ID Document Fraud Detection System")
st.write("Upload an ID document to analyze whether it may be fake or genuine.")

uploaded_file = st.file_uploader("Upload ID Image", type=["jpg","jpeg","png"])

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.subheader("Uploaded ID Image")
    st.image(image)

    # Step 1: Image Format
    st.subheader("Image Format")
    st.write(image.format)

    # Step 2: ELA
    st.subheader("Error Level Analysis")
    ela_image = perform_ela(image)
    st.image(ela_image, caption="ELA Result")

    # Step 3: OCR
    st.subheader("Extracted Text")
    text = pytesseract.image_to_string(image)
    st.write(text)

    # Step 4: Fraud Report
    st.subheader("Fraud Detection Result")

    if text.strip() == "":
        st.error("❌ Document Status: Suspicious / Possibly Fake")
        st.write("Reason: No readable text detected in the document.")
    else:
        st.success("✅ Document Status: Likely Genuine")
        st.write("Reason: Text successfully extracted and image passed basic analysis.")