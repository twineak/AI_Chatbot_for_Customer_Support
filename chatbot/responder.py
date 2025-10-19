import json, os, re
from django.conf import settings
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

# local imports
from .models import FAQ, Memory

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INTENTS_PATH = os.path.join(BASE_DIR, 'intents.json')

# Ensure nltk resources; will attempt download at runtime if missing (user may need internet)
try:
    import nltk
    nltk.data.find('tokenizers/punkt')
except Exception:
    try:
        import nltk
        nltk.download('punkt')
    except Exception:
        pass

ps = PorterStemmer()

def normalize(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    return text

def keywords_from_text(text):
    text = normalize(text)
    tokens = word_tokenize(text)
    stems = [ps.stem(t) for t in tokens if t.isalnum()]
    return stems

def load_intents():
    with open(INTENTS_PATH, 'r', encoding='utf-8') as f:
        return json.load(f)

INTENTS = load_intents()

def rule_based_response(user_text):
    user_keys = set(keywords_from_text(user_text))
    best = None
    best_score = 0
    for intent in INTENTS.get('intents', []):
        intent_keys = set()
        for p in intent.get('patterns', []):
            intent_keys.update(keywords_from_text(p))
        score = len(user_keys & intent_keys)
        if score > best_score:
            best_score = score
            best = intent
    if best and best_score > 0:
        # simple rotation of responses
        return best.get('responses', [None])[0]
    return None

def faq_lookup(user_text):
    # Try exact or fuzzy match against FAQs in DB
    # Exact lowercase containment
    qs = FAQ.objects.filter(question__icontains=user_text)[:1]
    if qs.exists():
        return qs.first().answer
    # Otherwise try keyword overlap with stored FAQ questions
    user_keys = set(keywords_from_text(user_text))
    best = None
    best_score = 0
    for faq in FAQ.objects.all():
        q_keys = set(keywords_from_text(faq.question))
        score = len(user_keys & q_keys)
        if score > best_score:
            best_score = score
            best = faq
    if best and best_score > 0:
        return best.answer
    return None

def remember_unknown(user_text):
    # create Memory record for admin to review
    Memory.objects.create(user_question=user_text)

def generate_response(user_text):
    # 1. try FAQs in DB
    faq_resp = faq_lookup(user_text)
    if faq_resp:
        return faq_resp, 'faq'

    # 2. rule-based intents
    rb = rule_based_response(user_text)
    if rb:
        return rb, 'intent'

    # 3. Optional: if transformers conversation available (not implemented here), fall back to transformer...
    # We deliberately do not require transformers; if user has it installed, they can extend.
    # 4. Save unknown to memory and return fallback
    remember_unknown(user_text)
    return "I didn't quite understand that — I've added this to memory for review by our support team.", 'memory'
