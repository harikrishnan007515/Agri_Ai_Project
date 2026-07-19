"""
Ollama phi3 Client
Handles all communication with local Ollama API
"""

import requests
import json
import time
import streamlit as st
from typing import Optional, Generator

OLLAMA_BASE = "http://localhost:11434"
DEFAULT_MODEL = "phi3"

# ── Language Definitions ────────────────────────────────────────────────────
LANGUAGES = {
    "English":   {"code": "en", "flag": "🇬🇧", "native": "English",   "locale": "en-IN"},
    "Tamil":     {"code": "ta", "flag": "🇮🇳", "native": "தமிழ்",    "locale": "ta-IN"},
    "Hindi":     {"code": "hi", "flag": "🇮🇳", "native": "हिन्दी",   "locale": "hi-IN"},
    "Telugu":    {"code": "te", "flag": "🇮🇳", "native": "తెలుగు",   "locale": "te-IN"},
    "Kannada":   {"code": "kn", "flag": "🇮🇳", "native": "ಕನ್ನಡ",   "locale": "kn-IN"},
    "Malayalam": {"code": "ml", "flag": "🇮🇳", "native": "മലയാളം",  "locale": "ml-IN"},
    "Bengali":   {"code": "bn", "flag": "🇮🇳", "native": "বাংলা",    "locale": "bn-IN"},
    "Marathi":   {"code": "mr", "flag": "🇮🇳", "native": "मराठी",    "locale": "mr-IN"},
    "Punjabi":   {"code": "pa", "flag": "🇮🇳", "native": "ਪੰਜਾਬੀ",  "locale": "pa-IN"},
    "Odia":      {"code": "or", "flag": "🇮🇳", "native": "ଓଡ଼ିଆ",   "locale": "or-IN"},
}

# ── Query Categories ────────────────────────────────────────────────────────
CATEGORIES = {
    "Crop Disease":  {"id": "crop_disease",  "icon": "🦠", "color": "#D85A30"},
    "Fertilizer":    {"id": "fertilizer",    "icon": "🧪", "color": "#639922"},
    "Irrigation":    {"id": "irrigation",    "icon": "💧", "color": "#1D9E75"},
    "Market Price":  {"id": "market_price",  "icon": "📈", "color": "#BA7517"},
    "Weather":       {"id": "weather",       "icon": "⛅", "color": "#378ADD"},
    "Pest Control":  {"id": "pest_control",  "icon": "🐛", "color": "#993C1D"},
    "Soil Health":   {"id": "soil_health",   "icon": "🌱", "color": "#27500A"},
    "Seed Variety":  {"id": "seed_variety",  "icon": "🌾", "color": "#3B6D11"},
    "Govt Scheme":   {"id": "govt_scheme",   "icon": "🏛️", "color": "#185FA5"},
    "General Query": {"id": "other",         "icon": "📋", "color": "#5F5E5A"},
}

# ── Language Detection ──────────────────────────────────────────────────────
def detect_language(text: str) -> str:
    """Detect language from Unicode script ranges."""
    ranges = {
        "Tamil":     (0x0B80, 0x0BFF),
        "Telugu":    (0x0C00, 0x0C7F),
        "Kannada":   (0x0C80, 0x0CFF),
        "Malayalam": (0x0D00, 0x0D7F),
        "Bengali":   (0x0980, 0x09FF),
        "Punjabi":   (0x0A00, 0x0A7F),
        "Odia":      (0x0B00, 0x0B7F),
    }
    for char in text:
        cp = ord(char)
        for lang, (lo, hi) in ranges.items():
            if lo <= cp <= hi:
                return lang
        # Devanagari (Hindi/Marathi)
        if 0x0900 <= cp <= 0x097F:
            return "Hindi"
    return "English"

# ── Query Classification ────────────────────────────────────────────────────
CLASSIFICATION_PATTERNS = {
    "Crop Disease": [
        r"disease|yellow|wilt|spot|blight|rot|fungus|virus|bacterial|mosaic|rust|smut|leaf curl",
        r"நோய்|மஞ்சள்|रोग|కీటకాలు|ರೋಗ|രോഗം|ব্যাধি|रोग"
    ],
    "Pest Control": [
        r"pest|insect|worm|larva|caterpillar|aphid|bollworm|whitefly|thrips|mite|beetle",
        r"கீடம்|கொசு|कीट|పురుగు|ಕೀಟ|പ്രാണി"
    ],
    "Fertilizer": [
        r"fertilizer|urea|npk|dap|nutrient|manure|compost|nitrogen|phosphor|potash|micronutrient",
        r"உரம்|खाद|ఎరువు|ಗೊಬ್ಬರ|വളം|সার"
    ],
    "Irrigation": [
        r"water|irrigat|drip|flood|sprinkler|moisture|canal|borewell|pump|tank",
        r"நீர்|पानी|सिंचाई|నీరు|ನೀರಾವರಿ|ജലസേചനം|জল"
    ],
    "Soil Health": [
        r"soil|ph|organic|carbon|clay|sandy|loam|erosion|fertility|salinity|drainage",
        r"மண்|मिट्टी|నేల|ಮಣ್ಣು|മണ്ണ്|মাটি"
    ],
    "Seed Variety": [
        r"seed|variety|hybrid|cultivar|germination|sowing|seedling|nursery|certified",
        r"விதை|बीज|విత్తనం|ಬೀಜ|വിത്ത്|বীজ"
    ],
    "Market Price": [
        r"price|market|mandi|sell|rate|cost|profit|apmc|enam|income|revenue|msp",
        r"விலை|कीमत|ధర|ಬೆಲೆ|വില|দাম|किराया"
    ],
    "Weather": [
        r"rain|weather|forecast|monsoon|temperature|drought|humidity|flood|cyclone",
        r"மழை|बारिश|वर्षा|వర్షం|ಮಳೆ|മഴ|বৃষ্টি"
    ],
    "Govt Scheme": [
        r"scheme|subsidy|loan|insurance|pm kisan|fasal bima|kcc|msp|government|yojana|pmksy",
        r"திட்டம்|योजना|పథకం|ಯೋಜನೆ|പദ്ധതി|প্রকল্প"
    ],
}

def classify_query(text: str) -> tuple[str, float]:
    """
    Rule-based classification with confidence score.
    Returns (category_name, confidence_score).
    """
    import re
    t = text.lower()
    scores = {}

    for category, patterns in CLASSIFICATION_PATTERNS.items():
        score = 0
        for pattern in patterns:
            matches = re.findall(pattern, t, re.IGNORECASE | re.UNICODE)
            score += len(matches) * 0.25
        if score > 0:
            scores[category] = min(score, 0.97)

    if not scores:
        return "General Query", 0.55

    best_cat = max(scores, key=scores.get)
    base_conf = scores[best_cat]

    # Length bonus
    words = len(text.split())
    if words > 10: base_conf += 0.05
    if words > 20: base_conf += 0.03

    return best_cat, min(base_conf + 0.45, 0.97)

# ── Urgency Detection ───────────────────────────────────────────────────────
def detect_urgency(text: str) -> str:
    urgent_words = [
        "urgent", "emergency", "immediately", "dying", "wilting", "overnight",
        "today", "now", "help", "serious", "critical", "fast", "quickly",
        "அவசரம்", "तुरंत", "అత్యవసరం", "ತಕ್ಷಣ", "ഉടൻ"
    ]
    t = text.lower()
    return "high" if any(w in t for w in urgent_words) else "normal"

# ── Build System Prompt ─────────────────────────────────────────────────────
def build_system_prompt(language: str, category: str) -> str:
    cat_guidance = {
        "Crop Disease":  "Identify disease type (fungal/bacterial/viral). Recommend specific fungicide/bactericide with exact dosage (g/L or mL/L). Include preventive measures and spray schedule.",
        "Fertilizer":    "Recommend NPK ratio, application timing (basal/top dressing), and organic alternatives. Mention Soil Health Card for precise dosage.",
        "Irrigation":    "Give irrigation frequency, quantity, and critical crop stages. Suggest water-saving methods. Mention PMKSY subsidy.",
        "Market Price":  "Guide on Agmarknet/eNAM portals. Mention MSP if applicable. Suggest FPO formation for better price.",
        "Weather":       "Advise on IMD Agromet bulletins, Meghdoot app. Recommend contingency crop plans.",
        "Pest Control":  "Use IPM approach: cultural → biological → chemical. Give chemical name, dosage, and safety precautions.",
        "Soil Health":   "Recommend soil testing, pH correction, organic matter addition. Mention Soil Health Card scheme.",
        "Seed Variety":  "Suggest certified seeds from ICAR/SAU. Include seed treatment and proper sowing method.",
        "Govt Scheme":   "Explain eligibility, benefits, and application process. List required documents.",
        "General Query": "Provide practical agricultural guidance. Direct to KVK and Kisan Call Centre 1800-180-1551.",
    }

    return f"""You are AgriAI, a highly knowledgeable and compassionate agricultural assistant for Indian farmers.

FARMER'S LANGUAGE: {language}
QUERY CATEGORY: {category}

RESPONSE INSTRUCTIONS:
1. If language is NOT English, respond PRIMARILY in {language} script, then add a brief English summary.
2. Be practical — mention locally available products, Indian crop names.
3. Reference relevant government schemes (PM-Kisan, PMFBY, PMKSY, Kisan Credit Card) when helpful.
4. Use simple, farmer-friendly language — avoid excessive jargon.
5. Structure your response with clear sections using **bold** headers.
6. Keep response to 200-300 words, actionable and specific.
7. Always end with: 📞 **Next Step** — one clear action the farmer should take.
8. For pesticides/chemicals, always include safety precautions.

CATEGORY GUIDANCE ({category}):
{cat_guidance.get(category, cat_guidance["General Query"])}

IMPORTANT: Be warm, empathetic, and respectful. Farmers trust you — give accurate, safe advice."""

# ── Ollama Health Check ─────────────────────────────────────────────────────
def check_ollama_status() -> dict:
    """Check if Ollama is running and phi3 is available."""
    try:
        r = requests.get(f"{OLLAMA_BASE}/api/tags", timeout=4)
        if r.status_code == 200:
            models = r.json().get("models", [])
            names = [m["name"] for m in models]
            # Accept phi3, phi3:mini, phi3.5, or any available model
            phi3 = next((n for n in names if "phi" in n.lower()), None)
            best_model = phi3 or (names[0] if names else DEFAULT_MODEL)
            return {
                "online": True,
                "models": names,
                "phi3_available": len(names) > 0,
                "model": best_model
            }
    except Exception:
        pass
    return {"online": False, "models": [], "phi3_available": False, "model": DEFAULT_MODEL}

# ── Main Query Function ─────────────────────────────────────────────────────
def query_ollama(
    user_query: str,
    language: str,
    category: str,
    history: Optional[list] = None,
    model: str = DEFAULT_MODEL,
    temperature: float = 0.7,
    max_tokens: int = 600,
) -> dict:
    """
    Send query to Ollama phi3 and return structured response.
    """
    system_prompt = build_system_prompt(language, category)
    messages = []

    # Include last 4 conversation turns for context
    if history:
        for turn in history[-4:]:
            messages.append({"role": turn["role"], "content": turn["content"]})

    messages.append({"role": "user", "content": user_query})

    payload = {
        "model": model,
        "system": system_prompt,
        "messages": messages,
        "stream": False,
        "options": {
            "temperature": temperature,
            "num_predict": max_tokens,
            "top_p": 0.9,
            "repeat_penalty": 1.1,
        }
    }

    start = time.time()
    try:
        response = requests.post(
            f"{OLLAMA_BASE}/api/chat",
            json=payload,
            timeout=90
        )
        response.raise_for_status()
        data = response.json()

        latency = int((time.time() - start) * 1000)
        text = data.get("message", {}).get("content", "")
        eval_count = data.get("eval_count", 0)
        eval_duration = data.get("eval_duration", 1) / 1e9
        tokens_per_sec = round(eval_count / eval_duration) if eval_duration > 0 else 0

        return {
            "success": True,
            "text": text,
            "latency_ms": latency,
            "tokens_per_sec": tokens_per_sec,
            "prompt_tokens": data.get("prompt_eval_count", 0),
            "completion_tokens": eval_count,
            "model": model,
        }
    except requests.exceptions.ConnectionError:
        return {"success": False, "error": "connection_error", "text": ""}
    except requests.exceptions.Timeout:
        return {"success": False, "error": "timeout", "text": ""}
    except Exception as e:
        return {"success": False, "error": str(e), "text": ""}

# ── Streaming Query ─────────────────────────────────────────────────────────
def query_ollama_stream(
    user_query: str,
    language: str,
    category: str,
    history: Optional[list] = None,
    model: str = DEFAULT_MODEL,
    temperature: float = 0.7,
    max_tokens: int = 600,
) -> Generator[str, None, None]:
    """
    Stream response from Ollama phi3 token by token.
    """
    system_prompt = build_system_prompt(language, category)
    messages = []
    if history:
        for turn in history[-4:]:
            messages.append({"role": turn["role"], "content": turn["content"]})
    messages.append({"role": "user", "content": user_query})

    payload = {
        "model": model,
        "system": system_prompt,
        "messages": messages,
        "stream": True,
        "options": {
            "temperature": temperature,
            "num_predict": max_tokens,
            "top_p": 0.9,
        }
    }

    try:
        with requests.post(
            f"{OLLAMA_BASE}/api/chat",
            json=payload,
            stream=True,
            timeout=120
        ) as response:
            response.raise_for_status()
            for line in response.iter_lines():
                if line:
                    data = json.loads(line.decode("utf-8"))
                    token = data.get("message", {}).get("content", "")
                    if token:
                        yield token
                    if data.get("done"):
                        break
    except Exception:
        yield ""

# ── List Models ─────────────────────────────────────────────────────────────
def list_ollama_models() -> list:
    try:
        r = requests.get(f"{OLLAMA_BASE}/api/tags", timeout=5)
        return r.json().get("models", [])
    except Exception:
        return []
