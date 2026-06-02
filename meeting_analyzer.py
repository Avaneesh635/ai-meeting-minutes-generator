import os
import json

from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(
    api_key=os.getenv("GOOGLE_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


def analyze_meeting(transcript):

    prompt = f"""
You are a professional meeting minutes assistant.

Analyze the meeting transcript.

Return ONLY valid JSON.

Do NOT return markdown.
Do NOT return explanations.
Do NOT wrap JSON in backticks.

Return exactly:

{{
    "meeting_title": "",
    "meeting_summary": "",
    "attendees": [],
    "key_decisions": [],
    "action_items": [],
    "deadlines": [],
    "risks": [],
    "next_steps": [],
    "follow_up_email": ""
}}
The follow_up_email field is REQUIRED.
Generate a complete professional email.
Never leave it empty.
Meeting Transcript:

{transcript}
"""

    try:

        response = model.generate_content(
            prompt,
            generation_config={
                "response_mime_type": "application/json"
            }
        )

        response_text = response.text.strip()

        return json.loads(response_text)

    except Exception as e:

        return {
            "meeting_title": "Error",
            "meeting_summary": str(e),
            "attendees": [],
            "key_decisions": [],
            "action_items": [],
            "deadlines": [],
            "risks": [],
            "next_steps": [],
            "follow_up_email": ""
        }