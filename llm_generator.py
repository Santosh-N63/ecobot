import os
import fitz  # PyMuPDF
from google import genai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise RuntimeError("GOOGLE_API_KEY not set in .env file")

# Configure Gemini API — using default v1beta which supports gemini-2.x models
client = genai.Client(api_key=api_key)


def extract_text_from_pdf(filepath):
    """Extract text from the provided environmental reference PDF file."""
    if not filepath:
        return ""
    try:
        doc = fitz.open(filepath)
        text = ""
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            text += page.get_text()
        return text
    except Exception as e:
        print(f"Error processing PDF: {e}")
        return ""


def generate_environmental_campaign(campaign_details, pdf_text=""):
    """
    Generate a full environmental awareness campaign using Gemini AI.
    Covers: headline, body copy, hashtags, CTA, and target audience insights.
    """

    pdf_section = f"""
    Reference Material (from uploaded PDF):
    {pdf_text[:6000]}
    """ if pdf_text.strip() else ""

    prompt = f"""
You are a world-class Environmental Campaign Strategist with deep expertise in climate change,
conservation, sustainability, and eco-advocacy communications.

Your task is to create a compelling, authentic, and action-driven ENVIRONMENTAL AWARENESS CAMPAIGN
for the following initiative. The campaign must:
- Inspire genuine urgency without fear-mongering
- Be scientifically accurate and avoid greenwashing
- Motivate real behavioral or policy change
- Use emotionally resonant, human-centered language
- Be tailored specifically to eco-conscious and nature-connected audiences

{pdf_section}

ENVIRONMENTAL CAMPAIGN BRIEF:
- Initiative Name   : {campaign_details['initiative']}
- Environmental Cause : {campaign_details['cause']}
- Campaign Goal     : {campaign_details['goal']}
- Target Audience   : {campaign_details['audience']}
- Platform          : {campaign_details['platform']}
- Budget (INR/USD)  : {campaign_details['budget']}
- Organization/NGO  : {campaign_details.get('organization', 'Independent Initiative')}
- Website           : {campaign_details.get('website', '')}

Respond EXACTLY in this format — no extra text before or after:

HEADLINE: [A powerful, emotionally resonant campaign headline — max 12 words]
BODY: [3-5 sentence compelling campaign message with urgency, empathy, and a clear call-to-action]
CTA: [A short, specific call-to-action button text — max 6 words]
HASHTAGS: [5-8 relevant environmental hashtags]
AUDIENCE_INSIGHT: [1-2 sentences on why this audience cares and how to reach them]
ECO_IMPACT: [1 sentence describing the tangible environmental impact this campaign aims to achieve]
"""

    try:
        # Try models in order — fallback if quota exceeded
        # Only models confirmed available for this API key (via ListModels)
        models_to_try = ['gemini-2.0-flash', 'gemini-2.0-flash-lite', 'gemini-2.5-flash']
        response = None
        last_error = None

        for model_name in models_to_try:
            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=prompt
                )
                break  # success — stop trying
            except Exception as model_err:
                err_str = str(model_err)
                last_error = err_str
                if '429' in err_str or 'RESOURCE_EXHAUSTED' in err_str or 'quota' in err_str.lower():
                    print(f"⚠️ Quota exceeded on {model_name}, trying next model...")
                    continue
                else:
                    raise  # non-quota error — raise immediately

        if response is None:
            raise Exception(
                "API quota exceeded. Your free tier limit has been reached. "
                "Please wait a few minutes and try again, or upgrade your Google AI API plan at "
                "https://aistudio.google.com/"
            )

        content = response.text.strip()

        result = {
            "headline": "",
            "body": "",
            "cta": "",
            "hashtags": "",
            "audience_insight": "",
            "eco_impact": ""
        }

        # Multi-line body support
        lines = content.split('\n')
        current_key = None

        for line in lines:
            if line.startswith("HEADLINE:"):
                result["headline"] = line.split("HEADLINE:", 1)[1].strip()
                current_key = None
            elif line.startswith("BODY:"):
                result["body"] = line.split("BODY:", 1)[1].strip()
                current_key = "body"
            elif line.startswith("CTA:"):
                result["cta"] = line.split("CTA:", 1)[1].strip()
                current_key = None
            elif line.startswith("HASHTAGS:"):
                result["hashtags"] = line.split("HASHTAGS:", 1)[1].strip()
                current_key = None
            elif line.startswith("AUDIENCE_INSIGHT:"):
                result["audience_insight"] = line.split("AUDIENCE_INSIGHT:", 1)[1].strip()
                current_key = None
            elif line.startswith("ECO_IMPACT:"):
                result["eco_impact"] = line.split("ECO_IMPACT:", 1)[1].strip()
                current_key = None
            elif current_key == "body" and line.strip():
                result["body"] += " " + line.strip()

        # Fallbacks
        if not result["headline"]:
            result["headline"] = f"Act Now for {campaign_details['initiative']} 🌍"
        if not result["body"]:
            result["body"] = (
                f"Our planet needs us. The {campaign_details['initiative']} initiative is working to "
                f"{campaign_details['goal']}. Every action counts — join the movement today and be the "
                f"change our environment desperately needs."
            )
        if not result["cta"]:
            result["cta"] = "Join the Movement"
        if not result["hashtags"]:
            result["hashtags"] = "#ClimateAction #EcoWarrior #SaveOurPlanet #Sustainability #GreenFuture"
        if not result["eco_impact"]:
            result["eco_impact"] = f"This campaign supports {campaign_details['cause']}."

        return result

    except Exception as e:
        print(f"Error generating environmental campaign: {str(e)}")
        return {
            "headline": "Error generating campaign",
            "body": f"An error occurred: {str(e)}",
            "cta": "Try Again",
            "hashtags": "#ClimateAction",
            "audience_insight": "",
            "eco_impact": ""
        }
