import os
import time
import warnings
import requests
from PIL import Image, ImageDraw, ImageFont

import streamlit as st
from dotenv import load_dotenv
from transformers import pipeline
from gtts import gTTS
from googletrans import Translator

# ------------------ SETUP ------------------
warnings.filterwarnings("ignore")
load_dotenv()

HUGGINGFACE_TOKEN = os.getenv("HUGGINGFACE_TOKEN")
translator = Translator()

# ------------------ PROGRESS ------------------
def progress_bar(n):
    bar = st.progress(0, text="Generating AI magic ✨")
    for i in range(n):
        time.sleep(0.02)
        bar.progress(i + 1)
    bar.empty()

# ------------------ IMAGE → TEXT ------------------
def generate_text_from_image(path):
    pipe = pipeline("image-to-text", model="Salesforce/blip-image-captioning-base")
    return pipe(path)[0]["generated_text"]

# ------------------ STORY (MOOD BASED) ------------------
def generate_story(scenario, mood):
    API_URL = "https://router.huggingface.co/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {HUGGINGFACE_TOKEN}",
        "Content-Type": "application/json"
    }

    prompt = f"""
    Write a {mood.lower()} short story in 60 words.
    Make it engaging and human-like.
    Scene: {scenario}
    """

    payload = {
        "model": "meta-llama/Llama-3.1-8B-Instruct",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.9
    }

    res = requests.post(API_URL, headers=headers, json=payload)

    if res.status_code == 200:
        return res.json()["choices"][0]["message"]["content"]
    else:
        return "A beautiful moment unfolds in a simple yet meaningful way."

# ------------------ AUDIO (MULTILINGUAL FIXED) ------------------
def generate_audio(text, lang):
    try:
        # Translate if Hindi
        if lang == "hi":
            text = translator.translate(text, dest="hi").text

        file = "audio.mp3"
        tts = gTTS(text=text, lang=lang)
        tts.save(file)

        return file

    except Exception as e:
        st.error(f"Audio error: {e}")
        return None

# ------------------ SHARE CARD ------------------
def create_card(image_path, story):
    img = Image.open(image_path).resize((600, 400))
    card = Image.new("RGB", (600, 700), (20, 20, 20))
    card.paste(img, (0, 0))

    draw = ImageDraw.Draw(card)

    try:
        font = ImageFont.truetype("arial.ttf", 20)
    except:
        font = ImageFont.load_default()

    # Wrap text
    lines = []
    words = story.split()
    line = ""
    for word in words:
        if len(line + word) < 40:
            line += word + " "
        else:
            lines.append(line)
            line = word + " "
    lines.append(line)

    y = 420
    for l in lines:
        draw.text((20, y), l, fill="white", font=font)
        y += 25

    file = "story_card.png"
    card.save(file)
    return file

# ------------------ MAIN ------------------
def main():
    st.set_page_config(page_title="Image to Story", layout="centered")

    st.title("🖼️ Image to Story Generator")

    # Mood selector
    mood = st.selectbox(
        "🎭 Select Mood",
        ["Happy", "Motivational", "Romantic", "Funny", "Horror"]
    )

    # Language selector
    lang_map = {
        "English": "en",
        "Hindi": "hi",
        "Spanish": "es"
    }

    language = st.selectbox("🌍 Select Audio Language", list(lang_map.keys()))

    uploaded = st.file_uploader("Upload Image", type=["jpg", "png", "jpeg"])

    if uploaded:
        path = uploaded.name
        with open(path, "wb") as f:
            f.write(uploaded.getbuffer())

        st.image(uploaded, use_container_width=True)

        progress_bar(100)

        # Process
        with st.spinner("Analyzing image..."):
            scenario = generate_text_from_image(path)

        with st.spinner("Generating story..."):
            story = generate_story(scenario, mood)

        with st.spinner("Generating audio..."):
            audio = generate_audio(story, lang_map[language])

        # Display
        st.subheader("📝 Description")
        st.write(scenario)

        st.subheader("📖 Story")
        st.write(story)

        if audio:
            st.audio(audio)

            with open(audio, "rb") as f:
                st.download_button("⬇️ Download Audio", f, file_name="story.mp3")

        # Share card
        card = create_card(path, story)

        st.subheader("📸 Shareable Card")
        st.image(card)

        with open(card, "rb") as f:
            st.download_button("⬇️ Download Card", f, file_name="story_card.png")

# ------------------
if __name__ == "__main__":
    main()