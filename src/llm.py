import json
import requests

OLLAMA_URL = 'http://localhost:11434/api/generate'
MODEL_NAME = "gemma3:1b"

def call_llama(model: str, prompt: str, stream: bool = False) -> dict:
    """
    Calls the Ollama API and returns parsed JSON.
    Handles network errors and malformed responses gracefully.
    """
    data = {
        "model": model,
        "prompt": prompt,
        "stream": stream,
        "format": "json"
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            data=json.dumps(data),
            headers={'Content-Type': 'application/json'},
            timeout=60  # ✅ Prevent hanging forever
        )

        if response.status_code == 200:
            raw_content = response.json().get('response', '{}')

            # ✅ Guard against malformed JSON from LLM
            try:
                return json.loads(raw_content)
            except json.JSONDecodeError as e:
                return {"error": f"LLM returned invalid JSON: {str(e)}"}
        else:
            return {"error": f"Ollama HTTP Error: {response.status_code}"}

    except requests.exceptions.ConnectionError:
        return {"error": "Cannot connect to Ollama. Is it running on port 11434?"}
    except requests.exceptions.Timeout:
        return {"error": "Ollama request timed out after 60 seconds."}
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}


def get_cycle_insights(user_profile: dict, period_history: list) -> dict:
    """
    Builds a prompt for Gemma 3 and returns cycle insights as a dict.
    """

    # ✅ Validate we have enough data before calling LLM
    if not period_history:
        return {"error": "No period history available."}

    history_summary = "\n".join([
        f"- Date: {e['date']}, Flow: {e['flow']}, Moods: {e.get('moods', [])}"
        for e in period_history
    ])

    prompt = f"""
    You are 'Luna', a Women's Health AI assistant.
    Analyze the following data and return a JSON object ONLY.
    Do not include any text outside the JSON.

    USER PROFILE:
    - Age: {user_profile.get('age', 'Unknown')}
    - Weight: {user_profile.get('weight', 'Unknown')}kg
    - Avg Cycle Length: {user_profile.get('avg_cycle', 28)} days
    - Period Duration: {user_profile.get('period_days', 5)} days

    PERIOD HISTORY:
    {history_summary}

    YOUR TASKS:
    1. Determine current cycle phase (Menstrual, Follicular, Ovulatory, Luteal).
    2. Predict 'next_period' date based on last entry + avg cycle length.
    3. Health Analysis: note irregularities if cycle varies > 7 days.
    4. Write a short supportive 'vibe_message' (max 2 sentences).

    RESPOND WITH THIS JSON STRUCTURE ONLY:
    {{
        "phase": "String",
        "next_period": "YYYY-MM-DD",
        "health_check": "String",
        "vibe_message": "String",
        "safety_disclaimer": "This is AI-generated, not medical advice."
    }}
    """

    result = call_llama(MODEL_NAME, prompt)

    defaults = {
        "phase": "Calculating...",
        "next_period": "Need more data",
        "health_check": "Keep logging to unlock deeper health trends.",
        "vibe_message": "You're doing great! Keep listening to your body. ✨",
        "safety_disclaimer": "AI-generated insight. Consult a doctor for medical advice."
    }

    if "error" in result:
        # ✅ Show the actual error in health_check for debugging
        defaults["health_check"] = f"AI Error: {result['error']}"
        return defaults

    return {**defaults, **result}
