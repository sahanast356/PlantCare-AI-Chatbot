# PlantCare Chatbot — Streamlit Edition (No API Key)

A simple plant-care chatbot built with Streamlit and Python. It runs without an API key, paid service, or external AI account.

**Important:** This is a rule-based chatbot with a small built-in plant knowledge base, not a large language model. It provides predefined guidance for common plant-care questions.

## Features

- Streamlit chat interface
- No API key required
- Plant guides for Aloe Vera, Money Plant, Snake Plant, Peace Lily, Tulsi, and Spider Plant
- Watering, sunlight, soil, fertilizer, yellow leaves, wilting, brown tips, and pest guidance
- Deployable on Streamlit Community Cloud

## Run on your computer

1. Install Python 3.9 or newer.
2. Open a terminal in this folder.
3. Install the dependency:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   python -m streamlit run app.py
   ```

5. Open the local URL shown in the terminal, usually `http://localhost:8501`.

## Host it free on Streamlit Community Cloud

1. Create or sign in to a GitHub account.
2. Create a **public** GitHub repository, for example `plantcare-chatbot`.
3. Upload these files and folders to the repository:
   - `app.py`
   - `plant_data.py`
   - `requirements.txt`
   - `README.md`
4. Visit https://share.streamlit.io/
5. Sign in with GitHub and click **Create app**.
6. Select your repository and branch (usually `main`).
7. Set **Main file path** to `app.py`.
8. Click **Deploy**.

Streamlit Community Cloud installs the packages listed in `requirements.txt`.

## Project structure

```text
plantcare_streamlit/
├── app.py
├── plant_data.py
├── requirements.txt
└── README.md
```

## Customize

Edit the `PLANTS` list and `get_plant_answer()` function in `plant_data.py` to add more plants and chatbot responses.

## Disclaimer

Plant symptoms can have several causes. This app provides general educational information and is not a substitute for expert diagnosis. Check the plant, soil, drainage, and local growing conditions.
