from django.conf import settings
import google.generativeai as genai


PREFERRED_MODELS = [
    # Prefer modern, generally available model aliases first
    'gemini-1.5-flash-latest',
    'gemini-1.5-pro-latest',
    'gemini-1.5-flash-8b-latest',
    # Fall back to older names
    'gemini-1.5-flash-8b',
    'gemini-1.5-flash',
    'gemini-1.5-pro',
    'gemini-1.0-pro',
]


def _get_first_available_model():
    genai.configure(api_key=settings.GOOGLE_API_KEY)
    last_error = None
    # 1) Try known-good names in order
    for model_name in PREFERRED_MODELS:
        try:
            model = genai.GenerativeModel(model_name)
            # Light sanity call: some SDK versions allow empty prompt; use a
            # small prompt to verify the model exists without consuming much.
            _ = model.generate_content("ping")
            return model
        except Exception as exc:  # noqa: BLE001 - surface provider errors
            last_error = exc
            continue
    # 2) Discover via list_models and pick any that supports generateContent
    try:
        models = list(genai.list_models())
        # Prefer 1.5 then any other that supports generateContent
        def score(m):
            n = getattr(m, 'name', '')
            s = 0
            if '1.5' in n:
                s += 10
            if 'flash' in n:
                s += 5
            if 'pro' in n:
                s += 3
            return s

        candidates = [
            m for m in models
            if 'generateContent' in getattr(m, 'supported_generation_methods', [])
        ]
        candidates.sort(key=score, reverse=True)
        for m in candidates:
            name = m.name.split('/')[-1] if '/' in m.name else m.name
            try:
                model = genai.GenerativeModel(name)
                _ = model.generate_content("ping")
                return model
            except Exception:
                continue
    except Exception:
        pass

    raise RuntimeError(f"No compatible Gemini model found. Last error: {last_error}")


def get_gemini_response(user_message: str) -> str:
    model = _get_first_available_model()
    system_prompt = (
        "You are DonAI, an AI-friendly assistant chatbot. Be concise, helpful, and kind."
    )
    # Keep to a single string for best cross-version compatibility
    response = model.generate_content(f"{system_prompt}\nUser: {user_message}")
    text = getattr(response, 'text', None)
    if text:
        return text.strip()
    try:
        return response.candidates[0].content.parts[0].text.strip()
    except Exception:
        return "Sorry, I couldn't generate a response right now."


