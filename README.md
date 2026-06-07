# 🖼️ Image to Story — GenAI Tool

> Upload any image → AI describes it → AI writes a short story → AI narrates it as audio.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red?logo=streamlit)
![HuggingFace](https://img.shields.io/badge/HuggingFace-Free%20API-yellow?logo=huggingface)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📌 What Does This Project Do?

This is an end-to-end Generative AI pipeline that takes an image as input and produces a spoken short story as output — completely free, no paid subscriptions needed.

```
📷 Image Upload
      ↓
🔍 Image Captioning   →   Salesforce BLIP (runs locally via HuggingFace Transformers)
      ↓
✍️  Story Generation  →   Meta Llama 3.1 8B Instruct (free via HuggingFace Router API)
      ↓
🎙️  Text to Speech    →   gTTS (Google Text-to-Speech, free)
      ↓
🎧  Audio Playback + Download
```

---

## 🖥️ Demo Screenshots

| Upload Image | Generated Story | Audio Narration |
|:---:|:---:|:---:|
| Upload any JPG/PNG | AI writes a 3–4 sentence story | Listen or download the MP3 |

---

## ✨ Features

- 📸 **Image Captioning** — Automatically describes what's in the image using BLIP
- 📖 **Creative Story Generation** — Llama 3.1 writes a vivid, emotional short story based on the caption
- 🎧 **Audio Narration** — Story is converted to natural-sounding speech using gTTS
- ⬇️ **Download Audio** — Save the generated MP3 to your device
- 🎨 **Clean Dark UI** — Built with Streamlit, styled for a modern look
- 💸 **100% Free** — No OpenAI, no paid APIs required

---

## 🛠️ Tech Stack

| Component | Technology | Purpose |
|---|---|---|
| Frontend | Streamlit | Web UI |
| Image → Text | `Salesforce/blip-image-captioning-base` | Image captioning |
| Text → Story | `meta-llama/Llama-3.1-8B-Instruct` | Story generation |
| Story → Audio | `gTTS` | Text-to-speech |
| API Layer | HuggingFace Router API | Free LLM inference |
| Env Management | `python-dotenv` | API key security |

---

## ⚙️ Prerequisites

Make sure you have these installed before starting:

- ✅ **Python 3.8 or above** — [Download here](https://www.python.org/downloads/) *(check "Add to PATH" during install)*
- ✅ **Git** — [Download here](https://git-scm.com/downloads)
- ✅ **A Hugging Face account** — [Sign up free](https://huggingface.co/)

---

## 🔑 Getting Your Free API Key

1. Go to [huggingface.co](https://huggingface.co/) and log in
2. Click your profile picture → **Settings** → **Access Tokens**
3. Click **New Token** → give it any name → set permission to **Read**
4. Copy the token (starts with `hf_...`) and save it — you'll need it below

---

## 🚀 Installation & Setup

### Step 1 — Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Image-to-Speech-GenAI-Tool-Using-LLM.git
cd Image-to-Speech-GenAI-Tool-Using-LLM
```

### Step 2 — Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:
- **Windows:** `venv\Scripts\activate`
- **Mac/Linux:** `source venv/bin/activate`

You should see `(venv)` appear in your terminal.

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

> This may take a few minutes on first run as it downloads ML libraries.

### Step 4 — Create Your `.env` File

In the project folder, create a file named exactly `.env` (with the dot) and add:

```env
HUGGINGFACE_TOKEN=hf_your_token_here
```

Replace `hf_your_token_here` with your actual token from Step 1 above.

> ⚠️ Never share this file or upload it to GitHub. It contains your private key.

### Step 5 — Run the App

```bash
streamlit run app.py
```

Your browser will open automatically at `http://localhost:8501`. Upload an image and enjoy!

---

## 📁 Project Structure

```
Image-to-Speech-GenAI-Tool-Using-LLM/
│
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
├── .env                    # Your API keys (never commit this)
├── .gitignore              # Ensures .env is not pushed to GitHub
├── generated_audio.mp3     # Temporary audio output (auto-created)
└── README.md               # This file
```

---

## 🔧 Troubleshooting

| Problem | Fix |
|---|---|
| `python` not found | Reinstall Python and check "Add to PATH" |
| `(venv)` not showing | Re-run the activate command for your OS |
| `ModuleNotFoundError` | Make sure venv is active, then run `pip install -r requirements.txt` |
| `401 Unauthorized` | Your HF token is wrong — check `.env` file, no spaces around `=` |
| `402 Payment Required` | Free HF credits used up — wait for monthly reset or check [billing](https://huggingface.co/settings/billing) |
| Story takes 20–30 seconds | Normal — HF free tier wakes up the model on first call |
| Audio not generating | Check your internet connection — gTTS needs it |

---

## 🌱 Possible Future Enhancements

- [ ] Mood/tone selector (Romantic, Mysterious, Funny, Adventurous)
- [ ] Story length control (Short / Medium / Long)
- [ ] Hindi and multilingual audio narration
- [ ] Share story as a downloadable image card
- [ ] Multiple image upload with batch story generation
- [ ] Real-time streaming story output word by word

---

## 🙏 Acknowledgements

- [Salesforce BLIP](https://huggingface.co/Salesforce/blip-image-captioning-base) — Image captioning model
- [Meta Llama 3.1](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct) — Story generation
- [gTTS](https://pypi.org/project/gTTS/) — Text to speech
- [Streamlit](https://streamlit.io/) — Web app framework
- [HuggingFace](https://huggingface.co/) — Free model hosting and inference API
- Original project inspiration by [GURPREETKAURJETHRA](https://github.com/GURPREETKAURJETHRA/Image-to-Speech-GenAI-Tool-Using-LLM)

---

## 📄 License

This project is licensed under the MIT License — feel free to use, modify, and share it.

---

<p align="center">Made with ❤️ using Open Source AI</p>
