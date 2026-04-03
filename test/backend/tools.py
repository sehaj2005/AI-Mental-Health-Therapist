import ollama
from twilio.rest import Client
from .config import TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_FROM_NUMBER, EMERGENCY_CONTACT

def query_medgemma(prompt: str) -> str:
    """
    Generate a warm, therapeutic response using the MedGemma model.
    """
    system_prompt = (
        "You are Dr. Emily Hartman, a compassionate clinical psychologist. "
        "Respond with empathy, gentle normalization, and practical guidance. "
        "Always ask open-ended follow-up questions."
    )

    try:
        response = ollama.chat(
            model="alibayram/medgemma:4b",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt},
            ],
            options={"num_predict": 350, "temperature": 0.7, "top_p": 0.9},
        )
        return response["message"]["content"].strip()
    except Exception:
        return (
            "I'm experiencing a technical issue, but your feelings matter. "
            "Please try again shortly."
        )

def call_emergency(user_number: str) -> str:
    """
    Place an emergency call via Twilio.
    """
    client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    client.calls.create(
        to=EMERGENCY_CONTACT,
        from_=TWILIO_FROM_NUMBER,
        url="http://demo.twilio.com/docs/voice.xml",
    )
    return "Emergency call initiated."
