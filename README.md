# SMS AI Assistant 🤖📱

An AI-powered SMS chatbot built with FastAPI, Groq Llama 3.3, and httpSMS.

This application receives incoming SMS messages through a webhook, generates intelligent responses using AI, and automatically sends replies back via SMS.

## Features

* 📩 Receive incoming SMS messages via webhook
* 🤖 Generate AI-powered responses using Groq Llama 3.3
* 📤 Send automatic SMS replies through httpSMS
* 🔄 Prevent duplicate message processing
* ⚡ FastAPI-based backend for high performance
* 🛡️ Error handling with fallback responses
* 📱 Fully automated two-way SMS conversations

---

## How It Works

1. A user sends an SMS to your phone number.
2. httpSMS forwards the message to your FastAPI webhook.
3. The application extracts the sender and message content.
4. Groq AI generates a short response.
5. The response is sent back to the user via SMS.
6. Duplicate messages are ignored using message ID tracking.

Flow:

User SMS → httpSMS Webhook → FastAPI → Groq AI → httpSMS → User

---

## Project Structure

```text
sms-ai-assistant/
│
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

## Requirements

* Python 3.10+
* Groq API Key
* httpSMS Account
* Public URL for webhooks (Ngrok, VPS, Railway, Render, etc.)

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/sms-ai-assistant.git

cd sms-ai-assistant
```

### Create a Virtual Environment

Windows:

```bash
python -m venv venv

venv\Scripts\activate
```

Linux / macOS:

```bash
python3 -m venv venv

source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a file named `.env` in the project root.

```env
GROQ_API_KEY=your_groq_api_key

HTTPSMS_API_KEY=your_httpsms_api_key

FROM_NUMBER=+1234567890
```

### Variable Explanation

| Variable        | Description                          |
| --------------- | ------------------------------------ |
| GROQ_API_KEY    | Your Groq API key                    |
| HTTPSMS_API_KEY | Your httpSMS API key                 |
| FROM_NUMBER     | Phone number registered with httpSMS |

---

## Configure the Application

Update your code to load environment variables:

```python
from dotenv import load_dotenv
import os

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
HTTPSMS_API_KEY = os.getenv("HTTPSMS_API_KEY")
FROM_NUMBER = os.getenv("FROM_NUMBER")
```

---

## Run the Server

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

You should see:

```text
INFO: Uvicorn running on http://127.0.0.1:8000
```

---

## Expose Your Local Server

If testing locally, use Ngrok:

Install Ngrok and run:

```bash
ngrok http 8000
```

Example output:

```text
https://abc123.ngrok-free.app
```

Your webhook URL becomes:

```text
https://abc123.ngrok-free.app/sms/incoming
```

---

## Configure httpSMS Webhook

In your httpSMS dashboard:

1. Open Webhook Settings
2. Set the webhook URL to:

```text
https://your-domain.com/sms/incoming
```

or

```text
https://abc123.ngrok-free.app/sms/incoming
```

3. Save the configuration.

---

## Example Incoming Payload

```json
{
  "data": {
    "message_id": "12345",
    "contact": "+911234567890",
    "content": "Hello AI"
  }
}
```

---

## Example Response Flow

User sends:

```text
Hello AI
```

Groq generates:

```text
Hi! How can I help you today?
```

SMS sent back:

```text
Hi! How can I help you today?
```

---

## API Endpoint

### POST /sms/incoming

Receives incoming SMS messages from httpSMS.

Request:

```http
POST /sms/incoming
```

Response:

```json
{
  "status": "Message delivered",
  "ai_reply": "Hello! How can I assist you?",
  "message_id": "12345"
}
```

---

## Duplicate Message Protection

The application stores processed message IDs and ignores repeated webhook deliveries.

Example:

```text
Message ID: 12345
```

If the same ID arrives again:

```json
{
  "status": "duplicate",
  "message_id": "12345"
}
```

This prevents users from receiving duplicate replies.

---

## Security Recommendations

Never store API keys directly in your code.

Use:

* Environment variables
* `.env` files
* Secret managers in production

Add `.env` to `.gitignore`:

```gitignore
.env
__pycache__/
*.pyc
venv/
```

---

## Production Deployment

You can deploy this application on:

* Railway
* Render
* DigitalOcean
* AWS EC2
* Azure
* Google Cloud
* Any VPS supporting Python

Remember to configure:

* GROQ_API_KEY
* HTTPSMS_API_KEY
* FROM_NUMBER

inside your hosting provider's environment variable settings.

---

## Dependencies

Example `requirements.txt`

```text
fastapi
uvicorn
groq
requests
python-dotenv
```

Install all dependencies:

```bash
pip install -r requirements.txt
```

---

## Tech Stack

* FastAPI
* Groq API
* Llama 3.3 70B
* httpSMS
* Python
* Uvicorn

---

## License

MIT License

Feel free to use, modify, and distribute this project.

---

## Contributing

Contributions, issues, and feature requests are welcome.

Fork the repository, create a new branch, and submit a pull request.

---

## Author

Built with ❤️ using FastAPI, Groq AI, and httpSMS.
