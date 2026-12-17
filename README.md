# AI Fridge Assistant

Elective Course – Integrating AI into Applications (5-Week Development Project)

AI Fridge Assistant is a full-stack web and mobile application for managing fridge/pantry inventory, tracking expiration dates, organizing shopping lists, and generating personalized recipes using multimodal and local AI models (**OpenAI GPT**, **Google Gemini**, **Whisper**, and **Llama via Ollama**).

---

## Project Structure

```text
Fridge-AI-Assistant/
├── backend/                    # FastAPI REST API + SQLAlchemy ORM
│   ├── app/
│   │   ├── api/v1/             # Versioned API endpoints (health, auth, fridge, ai, ...)
│   │   ├── core/               # Settings (.env) and database session setup
│   │   ├── models/             # SQLAlchemy ORM models
│   │   ├── schemas/            # Pydantic request/response schemas
│   │   ├── services/           # Business logic and AI provider integrations
│   │   └── main.py             # FastAPI entry point
│   ├── scripts/
│   │   └── check_ai_readiness.py  # Hardware, SDK, and AI endpoint diagnostics
│   ├── tests/                  # Pytest suite
│   └── requirements.txt        # Python dependencies
├── frontend/                   # Web frontend (HTML5, CSS3, JavaScript, Bootstrap)
│   ├── assets/
│   ├── css/
│   ├── js/
│   └── index.html
├── mobile/                     # Flutter mobile application (Dart)
│   ├── lib/
│   │   ├── core/
│   │   └── main.dart
│   ├── test/
│   ├── analysis_options.yaml
│   └── pubspec.yaml
├── docs/                       # Architecture, UML, ER diagrams, and screenshots
├── .env.example                # Environment variables template
├── .gitignore
└── README.md
```

---

## Database Schema (Initial ORM Models)

Implemented in `backend/app/models/`:
- `User` (`users`) — authentication credentials, dietary preferences, allergies, preferred AI provider
- `FridgeItem` (`fridge_items`) — food items, category, quantity, unit, storage location, expiration date
- `ShoppingListItem` (`shopping_list_items`) — shopping items, quantities, purchased state, recipe origin
- `Recipe` (`recipes`) — saved/generated recipes, ingredients, instructions, nutrition info, favorites, cooked count
- `Notification` (`notifications`) — expiration alerts and reminders
- `AIChatMessage` (`ai_chat_messages`) — text, image, and voice AI interaction history

---

## Setup & Running Locally

### 1. Environment Configuration
Copy `.env.example` to `.env` in the repository root and fill in your secrets/keys:
```bash
cp .env.example .env
```

### 2. Backend (Python + FastAPI)
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Start the FastAPI development server:
```bash
uvicorn app.main:app --reload
```
- API root: `http://127.0.0.1:8000/`
- Swagger UI docs: `http://127.0.0.1:8000/docs`
- Health check: `http://127.0.0.1:8000/api/v1/health`

Run backend tests:
```bash
pytest -v
```

### 3. AI Readiness & Hardware Check
Verify cloud AI API reachability, configured keys, and local Llama/Ollama compatibility:
```bash
backend/.venv/bin/python backend/scripts/check_ai_readiness.py
```

#### Local Model Recommendation (Apple M1 / 8 GB RAM)
- Install [Ollama](https://ollama.com/) and pull a 3B quantized model for comfortable memory headroom:
  ```bash
  ollama pull llama3.2:3b
  ```

### 4. Mobile App (Flutter)
> Requires the [Flutter SDK](https://docs.flutter.dev/get-started/install) installed locally.

```bash
cd mobile
flutter create .      # Generates android/ and ios/ platform runners if missing
flutter pub get
flutter test
flutter run
```
