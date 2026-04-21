from llm_generator import generate_environmental_campaign, extract_text_from_pdf


def process_environmental_campaign(campaign_details, pdf_path=None):
    """
    Process an environmental awareness campaign:
    1. Optionally extract context from a reference PDF (e.g., environmental report, policy doc)
    2. Generate full campaign content using Gemini AI
    """
    pdf_text = ""
    if pdf_path:
        pdf_text = extract_text_from_pdf(pdf_path)
        if pdf_text:
            print(f"✅ Extracted {len(pdf_text)} characters from reference PDF.")
        else:
            print("⚠️  Could not extract text from PDF — proceeding without it.")

    print(f"\n🌿 Generating environmental campaign for: {campaign_details['initiative']}")
    print(f"🎯 Cause: {campaign_details['cause']}")
    print(f"📢 Platform: {campaign_details['platform']}\n")

    result = generate_environmental_campaign(campaign_details, pdf_text)
    return result


if __name__ == "__main__":
    # Example: A climate action environmental campaign
    campaign_details = {
        'initiative': 'Plant a Billion Trees',
        'cause': 'Deforestation & Climate Change',
        'goal': 'Plant 1 billion trees globally by 2030 to restore ecosystems',
        'audience': 'Eco-conscious youth, NGOs, corporate sustainability teams',
        'platform': 'Instagram',
        'budget': 25000,
        'organization': 'GreenEarth Foundation',
        'website': 'https://greenearthfoundation.org'
    }

    result = process_environmental_campaign(campaign_details, pdf_path=None)

    print("═" * 60)
    print("🌍 ENVIRONMENTAL CAMPAIGN GENERATED")
    print("═" * 60)
    print(f"📰 HEADLINE     : {result['headline']}")
    print(f"📝 BODY         : {result['body']}")
    print(f"🔘 CTA          : {result['cta']}")
    print(f"#️⃣  HASHTAGS    : {result['hashtags']}")
    print(f"👥 AUDIENCE     : {result['audience_insight']}")
    print(f"🌱 ECO IMPACT   : {result['eco_impact']}")
    print("═" * 60)
