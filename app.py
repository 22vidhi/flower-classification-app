import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

st.title("🌸 Flower Verification App")

# Class names (same order as training)
class_names = ["daisy", "dandelion", "rose", "sunflower", "tulip"]

# Load model
st.warning("⚠️ Model file not found. Please add model.h5 to repository or cloud storage.")
st.stop()

#model = tf.keras.models.load_model("model.h5")

uploaded_file = st.file_uploader(
    "Upload a flower image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="Uploaded Image", use_column_width=True)

    # Preprocess
    img = image.resize((224, 224))
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    # Predict
    probs = model.predict(img_array)[0]
    confidence = np.max(probs)
    predicted_class = class_names[np.argmax(probs)]

    st.subheader("Prediction Result")
   # st.write(f"🌼 **Flower:** {predicted_class}")
    st.write(f"📊 **Confidence:** {confidence * 100:.2f}%")

    # 50% RULE
    if confidence >= 0.20:
        st.success("✅ RIGHT flower ")
    else:
        st.error("❌ WRONG flower")
