# 🌍 AI-Based Environment Campaign Creator

> An intelligent web application that uses **Google Gemini AI** to automatically generate powerful, authentic environmental awareness campaigns — complete with headlines, body copy, call-to-action, hashtags, and strategic insights.

---

## 📌 Table of Contents

- [About the Project](#about-the-project)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Getting Started](#getting-started)
- [Environment Variables](#environment-variables)
- [Running the Application](#running-the-application)
- [Using the Application](#using-the-application)
- [AI Prompt Engineering](#ai-prompt-engineering)
- [LLM Model Selection](#llm-model-selection)
- [Future Scope](#future-scope)
- [License](#license)

---

## About the Project

This project was built to solve a real problem — environmental campaigns often lack the right messaging to connect with audiences and inspire action. Manually writing campaign content requires time, expertise, and creativity that many NGOs, student organizations, and eco-advocates simply do not have.

This tool bridges that gap. By entering a few details about your environmental initiative, the AI generates a full campaign in seconds — scientifically grounded, emotionally resonant, and free from greenwashing.

The application supports causes such as:
- 🌳 Deforestation & Reforestation
- 🌊 Ocean Plastic Pollution
- ☀️ Renewable Energy
- 🐾 Biodiversity & Wildlife Conservation
- ♻️ Plastic-Free Living
- 🌫️ Air Pollution Control
- 💧 Clean Water Access
- 🌿 Sustainable Agriculture
- 🏙️ Green Urban Spaces
- And many more...

---

## Features

- ✅ **AI-Generated Campaign Copy** — Headline, body text, CTA, hashtags, audience insight, eco impact
- ✅ **15+ Environmental Causes** — Grouped dropdown with specific cause categories
- ✅ **8 Campaign Goals** — Awareness, fundraising, volunteering, petitions, behavior change, etc.
- ✅ **Multi-Platform Support** — Instagram, LinkedIn, Twitter/X, Facebook, YouTube, TikTok
- ✅ **PDF Reference Upload** — Upload an environmental report or research paper for context-aware generation
- ✅ **Copy to Clipboard** — One-click copy of the full campaign output
- ✅ **Strategic Insights Panel** — Audience targeting insight + eco impact statement
- ✅ **Duplicate Request Protection** — Prevents accidental double submissions
- ✅ **Rate Limiting** — Built-in API rate limiter for safe production use
- ✅ **Auto Model Fallback** — Tries multiple Gemini models if quota is exceeded
- ✅ **Responsive Design** — Works on desktop and mobile

---

## Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | HTML5, CSS3 (Vanilla), JavaScript |
| **Backend** | Python, Flask |
| **AI / LLM** | Google Gemini API (`google-genai` SDK) |
| **PDF Parsing** | PyMuPDF (fitz) |
| **Rate Limiting** | Flask-Limiter |
| **Environment Config** | python-dotenv |
| **Deployment** | Flask dev server (local) |

---

## Project Structure

```
AI-Based-Environment-Campaign-Creator/
│
├── app.py                  # Flask web application — routes, form handling
├── main.py                 # Campaign processing orchestrator
├── llm_generator.py        # Gemini AI prompt engineering & response parsing
│
├── templates/
│   ├── campaign_form.html  # Input form page (environment-themed UI)
│   └── campaign_result.html # Campaign results display page
│
├── uploads/                # Temporary storage for uploaded PDFs (auto-cleaned)
├── .env                    # Environment variables (API keys) — NOT committed to git
├── .env.example            # Template showing required environment variables
├── requirement.txt         # Python dependencies
└── readme.md               # Project documentation (this file)
```

---

## How It Works

```
User fills the form
        │
        ▼
Flask (app.py) receives POST request
        │
        ├──► If PDF uploaded → extract text using PyMuPDF
        │
        ▼
main.py → process_environmental_campaign()
        │
        ▼
llm_generator.py → builds a detailed prompt with:
        │   - Initiative name & cause
        │   - Campaign goal & target audience
        │   - Platform, budget, organization
        │   - PDF reference text (if uploaded)
        │
        ▼
Google Gemini API generates:
        │   HEADLINE / BODY / CTA / HASHTAGS
        │   AUDIENCE_INSIGHT / ECO_IMPACT
        │
        ▼
Response parsed & displayed on campaign_result.html
        │
        └──► Optional: Zapier webhook fires for social media automation
```

---

## Getting Started

### Prerequisites

Make sure you have the following installed:

- **Python 3.10 or higher**
- **pip** (Python package manager)
- A **Google Gemini API key** (free from [https://aistudio.google.com/apikey](https://aistudio.google.com/apikey))

---

### Step 1 — Clone or Download the Project

```bash
git clone https://github.com/your-username/AI-Based-Environment-Campaign-Creator.git
cd AI-Based-Environment-Campaign-Creator
```

Or download and extract the ZIP file, then open a terminal inside the project folder.

---

### Step 2 — Install Dependencies

```bash
pip install -r requirement.txt
```

This installs:
- `flask` — web framework
- `flask-limiter` — rate limiting
- `PyMuPDF` — PDF text extraction
- `google-genai` — Google Gemini AI SDK
- `python-dotenv` — load environment variables from `.env`
- `requests` — HTTP requests
- `pydash` — utility functions
- `werkzeug` — secure file uploads

---

### Step 3 — Get a Google Gemini API Key

1. Go to **[https://aistudio.google.com/apikey](https://aistudio.google.com/apikey)**
2. Sign in with your Google account
3. Click **"Create API Key"**
4. Select your Google Cloud project (or create one)
5. Copy the generated API key

> ⚠️ The free tier allows **15 requests/minute** and **1,500 requests/day**. For higher limits, enable billing at [console.cloud.google.com](https://console.cloud.google.com/).

---

### Step 4 — Create the `.env` File

Create a file named `.env` in the root of the project:

```bash
# On Windows (PowerShell):
Copy-Item .env.example .env

# On Mac/Linux:
cp .env.example .env
```

Then open `.env` and fill in your values:

```env
GOOGLE_API_KEY=your_google_gemini_api_key_here
SECRET_KEY=any_random_string_here
ZAPIER_WEBHOOK_URL=
```

> 📌 `ZAPIER_WEBHOOK_URL` is optional. Leave it empty if you don't use Zapier.

---

## Environment Variables

| Variable | Required | Description |
|---|---|---|
| `GOOGLE_API_KEY` | ✅ Yes | Your Google Gemini API key from AI Studio |
| `SECRET_KEY` | Optional | Flask session secret — can be any random string |
| `ZAPIER_WEBHOOK_URL` | Optional | Zapier Catch Hook URL for social media automation |

---

## Running the Application

```bash
python app.py
```

You should see output like:

```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

Open your browser and go to:

```
http://127.0.0.1:5000
```

---

## Using the Application

### Step 1 — Fill in the Campaign Form

| Field | Description | Example |
|---|---|---|
| Initiative / Campaign Name | Name of your environmental campaign | `Save India's Wetlands` |
| Environmental Cause | Pick from the dropdown | `Biodiversity & Wildlife Conservation` |
| Campaign Goal | What action do you want people to take? | `Drive Volunteer Sign-ups` |
| Target Audience | Who should see this campaign? | `Eco-conscious youth, college students` |
| Social Media Platform | Where will this campaign run? | `Instagram` |
| Organization / NGO Name | Your org name (optional) | `GreenIndia Trust` |
| Campaign Budget | Your budget in ₹ or $ | `15000` |
| Organization Website | Your website URL (optional) | `https://greenindiatrust.org` |
| Reference PDF | Upload an environmental report (optional) | Any PDF up to 10MB |

### Step 2 — Click "Generate Environmental Campaign"

The AI will process your input and generate:

- 📰 **Headline** — A powerful, emotionally resonant campaign headline
- 📝 **Body Copy** — 3–5 sentences with urgency, empathy, and a clear message
- 🔘 **Call To Action** — Short, specific button text (e.g. "Join the Cleanup Drive")
- #️⃣ **Hashtags** — 5–8 relevant environmental hashtags
- 👥 **Audience Insight** — Why this audience cares and how to reach them
- 🌱 **Eco Impact** — The tangible environmental outcome this campaign drives

### Step 3 — Copy and Use

Click **"Copy Full Campaign"** to copy the entire output to clipboard, then paste it directly into Instagram, LinkedIn, or any social media scheduler.

---

## AI Prompt Engineering

The AI prompt is carefully engineered to:

1. Assign the AI the role of an **"Environmental Campaign Strategist"**
2. Pass the full campaign brief as structured context
3. Optionally inject PDF content (first 6,000 characters) for RAG-style generation
4. Enforce a **strict response format** (HEADLINE / BODY / CTA / HASHTAGS / AUDIENCE_INSIGHT / ECO_IMPACT)
5. Require scientifically accurate, non-greenwashing language
6. Demand emotionally resonant, human-centered tone

If the AI's response doesn't match the format, a robust fallback parser extracts partial results and fills in sensible defaults.

---

## LLM Model Selection

| Model | Status | Reason |
|---|---|---|
| **gemini-2.0-flash** | ✅ Primary | Fast, structured output, free tier available |
| **gemini-2.0-flash-lite** | ✅ Fallback 1 | Lighter model, separate quota |
| **gemini-2.5-flash** | ✅ Fallback 2 | Latest model, most capable |
| GPT-4 | ❌ Not used | Expensive, not needed for this use case |
| Claude | ❌ Not used | Different API, less formatting consistency |
| LLaMA 2 | ❌ Not used | Requires local GPU, not practical for web app |

The app automatically tries all three models in order — if one hits a quota limit, it moves to the next one silently.

---

## Zapier Integration (Optional)

To automatically post generated campaigns to social media via Zapier:

1. Go to [zapier.com](https://zapier.com) → **Create Zap**
2. **Trigger:** Webhooks by Zapier → Catch Hook
3. Copy the Webhook URL → paste it into your `.env` as `ZAPIER_WEBHOOK_URL`
4. **Action:** Post to Instagram / LinkedIn / Twitter via your connected account

The app sends the following data to Zapier on each generation:
- `initiative`, `cause`, `goal`, `platform`
- `headline`, `body`, `cta`, `hashtags`, `eco_impact`
- `website`, `campaign_id`

---

## Future Scope

- [ ] Multi-language campaign generation (Hindi, Spanish, French, Tamil)
- [ ] Real-time posting via Meta Ads API and LinkedIn API
- [ ] A/B testing — generate 2 variants and compare engagement
- [ ] Campaign history dashboard with past saved campaigns
- [ ] Export campaign to PDF / PowerPoint format
- [ ] NGO profile management and branding integration
- [ ] Integration with petition platforms (Change.org, Avaaz)
- [ ] Analytics dashboard for tracking campaign performance
- [ ] Email campaign generation alongside social media posts
- [ ] Scheduled posting with date/time picker

---

## Troubleshooting

### ❌ `GOOGLE_API_KEY not set in .env file`
→ Make sure your `.env` file exists in the project root and contains `GOOGLE_API_KEY=your_key`

### ❌ `429 RESOURCE_EXHAUSTED — quota exceeded`
→ Your free tier daily/minute limit is reached. Wait 1 minute (for per-minute reset) or until midnight (for daily reset). Or get a fresh API key from [aistudio.google.com](https://aistudio.google.com/apikey).

### ❌ `404 NOT_FOUND — model not found for API version`
→ The model name is not valid for your API key's region or version. The app automatically tries fallback models. If all fail, get a new API key.

### ❌ `ModuleNotFoundError`
→ Run `pip install -r requirement.txt` to install missing dependencies.

---

## License

This project is open source and available under the [MIT License](LICENSE).

---

> 🌱 *Built with the belief that technology can and should be used to protect our planet.*
