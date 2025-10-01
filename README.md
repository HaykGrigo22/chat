# 💬 Django Realtime Chat

A real-time chat application built with Django Channels (WebSockets) and Daphne.
It allows users to exchange messages instantly inside chat rooms.

----
# 🚀 Features

User authentication (Django auth).
Create and join chat rooms.
Send and receive messages in real time using WebSocket.
Dynamic UI updates with HTMX.
Message history stored in the database.
Automatic cleanup of uploaded files (django-cleanup).

---

# 📦 Installation & Setup

**1. Clone the repository**
```bash
git clone https://github.com/username/django-chat.git
cd chat
```
**2. Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Configure environment variables**

**Create a .env file in the project root**:
```bash
SECRET_KEY=django-super-secret
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
```

**5. Apply migrations**
```bash
python manage.py migrate
```

**6. Create a superuser**
```bash
python manage.py createsuperuser
```

**7. Start the server**

**Run with Daphne**:
```bash
daphne -p 8000 main.asgi:application
```

**Or in development mode**:
```bash
python manage.py runserver
```

---
# ⚙️ Tech Stack

Django
 — backend framework.
Django Channels
 — WebSocket support.
Daphne
 — ASGI server.
HTMX
 — dynamic frontend updates.
django-cleanup
 — auto file cleanup.