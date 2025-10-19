# AI Chatbot for Customer Support (Django)

**Project:** AI Chatbot for Customer Support for Online Store  
**Tech:** Django, NLTK (fallback), optional Hugging Face Transformers  
**Purpose:** Text-based chat interface, predefined intents & responses, admin panel to manage FAQs, and a memory for learning new user questions.

## Features
- Simple text chat UI (web-based).
- Rule-based intent matching using keywords (from `intents.json`).
- Admin panel to manage FAQs (model: `FAQ`) and review memory entries (model: `Memory`).
- Memory system: unknown user questions are saved for admin review; admin can add them to FAQs so next time they are answered.
- Optional: if `transformers` is installed and a conversational model is available, the bot can attempt a transformer-based response — otherwise, it falls back to rule-based matching.

## Quick start (local)
1. Create a virtual environment (recommended) and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run migrations and create a superuser:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```
4. Start the dev server:
   ```bash
   python manage.py runserver
   ```
5. Open `http://127.0.0.1:8000/` to use the chat UI. Admin: `http://127.0.0.1:8000/admin/`.

## Files of interest
- `chatbot/intents.json` — predefined intents, sample keywords and responses.
- `chatbot/views.py` — chat logic and responder (rule-based + optional transformers).
- `chatbot/models.py` — `FAQ` and `Memory` models.
- `chatbot/admin.py` — register models to Django admin.
- `chatbot/templates/chatbot/chat.html` — simple chat UI.

## Notes
- This project is intentionally minimal so it is easy to read and extend.
- If you plan to use heavy transformer models (e.g., `facebook/blenderbot_small`), you'll need internet to download weights and a machine with enough RAM.
- To convert memory entries into permanent responses: visit Django admin, create/edit FAQs, and the bot will begin answering them.


