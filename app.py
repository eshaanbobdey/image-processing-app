import streamlit as st
import cv2
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

st.set_page_config(page_title="Image Processing App", layout="wide")

st.title("🖼️ Advanced Image Processing App")

if "history" not in st.session_state:
    st.session_state.history = []
if "redo_stack" not in st.session_state:
    st.session_state.redo_stack = []
if "current_image" not in st.session_state:
    st.session_state.current_image = None
if "original_image" not in st.session_state:
    st.session_state.original_image = None
if "last_uploaded" not in st.session_state:
    st.session_state.last_uploaded = None

uploaded_file = st.file_uploader("Upload an Image", type=["jpg", "png", "jpeg"])

if uploaded_file is None:
    st.session_state.current_image = None
    st.session_state.original_image = None
    st.session_state.history = []
    st.session_state.redo_stack = []
    st.session_state.last_uploaded = None
    st.warning("Please upload an image to begin.")
    st.stop()

image = Image.open(uploaded_file)
img = np.array(image)

if st.session_state.last_uploaded != uploaded_file.name:
    st.session_state.original_image = img.copy()
    st.session_state.current_image = img.copy()
    st.session_state.history = []
    st.session_state.redo_stack = []
    st.session_state.last_uploaded = uploaded_file.name

processed = st.session_state.current_image.copy()
original = st.session_state.original_image.copy()

st.sidebar.header("⚙️ Controls")

operation = st.sidebar.selectbox("Select Operation", [
    "None",
    "Grayscale",
    "Binary",
    "Histogram Equalization",
    "Complement",
    "Edge Detection",
    "Rotate",
    "Add Noise",
    "Noise Filter"
])

brightness = st.sidebar.slider("Brightness", -100, 100, 0)
contrast = st.sidebar.slider("Contrast", 1.0, 3.0, 1.0)

st.sidebar.subheader("↩️ Undo / Redo")

col1, col2 = st.sidebar.columns(2)

if col1.button("Undo"):
    if st.session_state.history:
        st.session_state.redo_stack.append(processed.copy())
        processed = st.session_state.history.pop()
        st.session_state.current_image = processed

if col2.button("Redo"):
    if st.session_state.redo_stack:
        st.session_state.history.append(processed.copy())
        processed = st.session_state.redo_stack.pop()
        st.session_state.current_image = processed

if operation != "None":
    st.session_state.history.append(processed.copy())
    st.session_state.redo_stack.clear()

processed = cv2.convertScaleAbs(processed, alpha=contrast, beta=brightness)

if operation == "Grayscale":
    processed = cv2.cvtColor(processed, cv2.COLOR_BGR2GRAY)
elif operation == "Binary":
    gray = cv2.cvtColor(processed, cv2.COLOR_BGR2GRAY)
    _, processed = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
elif operation == "Histogram Equalization":
    gray = cv2.cvtColor(processed, cv2.COLOR_BGR2GRAY)
    processed = cv2.equalizeHist(gray)
elif operation == "Complement":
    processed = cv2.bitwise_not(processed)
elif operation == "Edge Detection":
    gray = cv2.cvtColor(processed, cv2.COLOR_BGR2GRAY)
    processed = cv2.Canny(gray, 100, 200)
elif operation == "Rotate":
    processed = cv2.rotate(processed, cv2.ROTATE_90_CLOCKWISE)
elif operation == "Add Noise":
    noise = np.random.randint(0, 50, processed.shape, dtype='uint8')
    processed = cv2.add(processed, noise)
elif operation == "Noise Filter":
    processed = cv2.medianBlur(processed, 5)

if len(processed.shape) == 2:
    processed = cv2.cvtColor(processed, cv2.COLOR_GRAY2RGB)

st.session_state.current_image = processed

col1, col2 = st.columns(2)

with col1:
    st.subheader("Original Image")
    st.image(original, width="stretch")

with col2:
    st.subheader("Processed Image")
    st.image(processed, width="stretch")

if st.button("Show Histogram"):
    fig, ax = plt.subplots()
    ax.hist(processed.ravel(), bins=256)
    ax.set_title("Histogram")
    st.pyplot(fig)

processed_pil = Image.fromarray(processed)

st.download_button(
    label="Download Processed Image",
    data=processed_pil.tobytes(),
    file_name="processed.png",
    mime="image/png"
)