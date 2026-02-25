from sarvamai import SarvamAI
import os
from dotenv import load_dotenv

load_dotenv()

# Get your Sarvam AI API subscription key here: https://dashboard.sarvam.ai/admin
client = SarvamAI(
    api_subscription_key=os.getenv("SARVAM_API")
)

try:
    response = client.text.translate(
        input="Climate change is a pressing global issue.",
        source_language_code="en-IN",
        target_language_code="hi-IN",
        speaker_gender="Male",
        mode="formal",
        model="mayura:v1"
    )
    
    print(f"Translation: {response['translated_text']}")
    # Expected Output: जलवायु परिवर्तन एक अत्यावश्यक वैश्विक मुद्दा है।
    
except Exception as e:
    print(f"Translation failed: {e}")
