from flask import Flask, render_template, request
import os
import uuid
from werkzeug.utils import secure_filename
from datetime import datetime
from functools import wraps
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import requests
from main import process_environmental_campaign

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'eco-campaign-secret-2024')
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

limiter = Limiter(app=app, key_func=get_remote_address, default_limits=["10 per minute"])

ZAPIER_WEBHOOK_URL = os.environ.get("ZAPIER_WEBHOOK_URL", "")

request_cache = {}

def check_duplicates(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        request_data = request.form.copy()
        if 'pdf_file' in request.files:
            request_data['pdf_filename'] = secure_filename(request.files['pdf_file'].filename)
        signature = f"{get_remote_address()}-{str(sorted(request_data.items()))}"
        if signature in request_cache:
            return "Duplicate request blocked. Please wait a moment before resubmitting.", 429
        request_cache[signature] = datetime.now().timestamp()
        return f(*args, **kwargs)
    return decorated_function


@app.route('/', methods=['GET'])
def campaign_form():
    return render_template('campaign_form.html')


@app.route('/', methods=['POST'])
@limiter.limit("10/minute")
@check_duplicates
def handle_campaign():
    try:
        campaign_details = {
            'initiative': request.form['initiative'],
            'cause':      request.form['cause'],
            'goal':       request.form['goal'],
            'audience':   request.form['audience'],
            'platform':   request.form['platform'],
            'budget':     float(request.form['budget']),
            'organization': request.form.get('organization', ''),
            'website':    request.form.get('website', '')
        }

        # Handle optional PDF upload (environmental report, policy doc, etc.)
        pdf_path = None
        if 'pdf_file' in request.files:
            pdf_file = request.files['pdf_file']
            if pdf_file.filename != '':
                filename = secure_filename(pdf_file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                pdf_file.save(filepath)
                pdf_path = filepath

        # Generate the environmental campaign
        result = process_environmental_campaign(campaign_details, pdf_path)

        # Clean up uploaded PDF
        if pdf_path and os.path.exists(pdf_path):
            os.remove(pdf_path)

        # Optionally push to Zapier webhook (for social media automation)
        if ZAPIER_WEBHOOK_URL and ZAPIER_WEBHOOK_URL != "":
            try:
                unique_id = f"{datetime.now().strftime('%Y%m%d%H%M%S')}-{uuid.uuid4().hex[:8]}"
                zapier_payload = {
                    "idempotency_key": str(uuid.uuid4()),
                    "campaign_id": unique_id,
                    "initiative": campaign_details['initiative'],
                    "cause": campaign_details['cause'],
                    "goal": campaign_details['goal'],
                    "platform": campaign_details['platform'],
                    "headline": result.get('headline', ''),
                    "body": result.get('body', ''),
                    "cta": result.get('cta', ''),
                    "hashtags": result.get('hashtags', ''),
                    "eco_impact": result.get('eco_impact', ''),
                    "website": campaign_details['website']
                }
                requests.post(ZAPIER_WEBHOOK_URL, json=zapier_payload, timeout=10)
            except Exception as zapier_err:
                app.logger.warning(f"Zapier webhook failed (non-critical): {zapier_err}")

        return render_template(
            'campaign_result.html',
            campaign=campaign_details,
            result=result
        )

    except Exception as e:
        app.logger.error(f"Error generating environmental campaign: {str(e)}")
        return render_template('campaign_form.html', error=str(e)), 500


if __name__ == "__main__":
    app.run(debug=True)
