# 🗳️ Election Process Education Assistant

## 🎯 Problem Statement
Elections are complex processes with many rules, deadlines, and requirements. Many voters struggle to find clear, accessible information on how to register and vote, leading to confusion and lower voter turnout.

## 💡 Solution Approach & Architecture
This project solves the problem by providing a **Hybrid AI Assistant**. 
It uses a highly accurate, fast **Rule-Based Intent Engine** for common questions (registration, voting, timelines), and seamlessly falls back to a **Generative AI Model (OpenAI GPT-4o-mini)** for unpredictable, natural-language queries.

```text
[User Browser] <--- HTTP/JSON ---> [Flask Backend]
      |                                  |
   (Rich UI)                    (Hybrid Intent + AI Engine)
      |                                  |
[script.js]              [election_data.json] OR [OpenAI API]
```

## ✨ Features (The "Wow" Factor)
* **Hybrid Smart Responses**: Blends determinism (JSON configs) with AI fallback.
* **Premium Interactive UI**: Card layout, glassmorphism hints, and iMessage-style chat bubbles with smooth scrolling.
* **Guided Mode**: Interactive onboarding flow (just type `start`).
* **Follow-Up Suggestions**: The assistant proactively suggests next steps (e.g. `➡️ Try: 'Show timeline'`).
* **Security & Tests**: Protected against XSS via input sanitization, safe `.env` handling, and includes Python assertions for backend testing.

## 🚀 How to Run Locally

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up Environment variables:**
   Create a `.env` file in the root directory and add your OpenAI API Key if you want AI fallbacks enabled. If not, the assistant will fall back to a helpful "Did you mean?" menu.
   ```env
   OPENAI_API_KEY=your_key_here
   ```

3. **Run the Server:**
   ```bash
   python -m backend.app
   ```

4. **Run the Tests:**
   ```bash
   python tests/test_election.py
   ```

## 🌐 Deployment Plan (Google Cloud Run)
The application is pre-containerized with Docker.

```bash
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/election-app
gcloud run deploy --image gcr.io/YOUR_PROJECT_ID/election-app --platform managed
```

## 🔮 Future Scope
* **Google Translate API integration** for multilingual support.
* **Google Maps API integration** to find real-world local polling stations.
