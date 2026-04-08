import streamlit as st
import torch

try:
    from diffusers import StableDiffusionPipeline
except ImportError:
    from diffusers import DiffusionPipeline as StableDiffusionPipeline

# Page config
st.set_page_config(page_title="Text to Image Generator", layout="centered")

st.title("🧠 Text → Image Generator (Hugging Face)")
st.write("Enter a prompt and generate an AI image")

# Load model (cache to avoid reloading)
@st.cache_resource
def load_model():
    model_id = "runwayml/stable-diffusion-v1-5"  # lighter model
    pipe = StableDiffusionPipeline.from_pretrained(
        model_id,
        torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32
    )
    pipe = pipe.to("cuda" if torch.cuda.is_available() else "cpu")
    return pipe

pipe = load_model()

# User input
prompt = st.text_area(
    "Enter your prompt:",
    ""
)

# Generate button
if st.button("Generate Image 🚀"):
    if prompt.strip() == "":
        st.warning("Please enter a prompt!")
    else:
        with st.spinner("Generating image... ⏳"):
            image = pipe(prompt).images[0]

        st.image(image, caption="Generated Image", use_container_width=True)

        # Save option
        image.save("generated_image.png")
        st.success("Image generated and saved as generated_image.png ✅")
