# Messenger Bot

A Facebook Messenger bot built with FastAPI that provides customer support, order management, and RAG (Retrieval-Augmented Generation) capabilities.

## Features

- 🤖 **Facebook Messenger Integration**: Handle webhook events and send messages
- 🧠 **RAG System**: Intelligent responses using vector search and LLM
- 📊 **Google Sheets Integration**: Log conversations and orders
- 📦 **Order Management**: Create, track, and manage orders
- 🔄 **Background Tasks**: Celery workers for async processing
- 🐳 **Docker Support**: Easy deployment with Docker Compose

## Project Structure

```
messenger-bot/
├─ app/
│  ├─ main.py                # FastAPI app + include routers
│  ├─ config.py              # env & settings
│  ├─ fb_webhook.py          # facebook webhook routes & verification
│  ├─ messenger.py           # send_message, templates, quick_replies
│  ├─ handlers.py            # handle incoming messages, flows
│  ├─ sheets.py              # Google Sheets helpers (append/update/read)
│  ├─ orders.py              # order model + order operations
│  ├─ rag.py                 # retrieval + LLM prompt logic
│  ├─ workers.py             # celery/worker tasks (optional)
│  └─ models.py              # pydantic models
├─ scripts/
│  ├─ index_docs.py          # index FAQ/product docs to vector store
├─ Dockerfile
├─ docker-compose.yml
├─ requirements.txt
├─ .env
└─ README.md
```

## Setup

### 1. Environment Configuration

Copy the `.env` file and update the configuration:

```bash
cp .env.example .env
```

Update the following variables in `.env`:
- `FACEBOOK_APP_SECRET`: Your Facebook app secret
- `FACEBOOK_PAGE_ACCESS_TOKEN`: Your Facebook page access token
- `FACEBOOK_VERIFY_TOKEN`: Your webhook verify token
- `OPENAI_API_KEY`: Your OpenAI API key
- `GOOGLE_SHEETS_ID`: Your Google Sheets ID

### 2. Google Sheets Setup

1. Create a Google Cloud Project
2. Enable the Google Sheets API
3. Create a service account and download the credentials JSON
4. Place the credentials file as `credentials.json` in the project root
5. Share your Google Sheet with the service account email

### 3. Facebook App Setup

1. Create a Facebook App at [developers.facebook.com](https://developers.facebook.com)
2. Add Messenger product to your app
3. Create a page and get the page access token
4. Set up webhook URL: `https://yourdomain.com/webhook/`
5. Subscribe to `messages` and `messaging_postbacks` events

## Installation

### Using Docker (Recommended)

```bash
# Build and start all services
docker-compose up -d

# View logs
docker-compose logs -f messenger-bot
```

### Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Start Redis (required for Celery)
redis-server

# Start the application
uvicorn app.main:app --reload

# Start Celery worker (in another terminal)
celery -A app.workers.celery_app worker --loglevel=info

# Start Celery beat (in another terminal)
celery -A app.workers.celery_app beat --loglevel=info
```

## Usage

### Indexing Documents

Before using the RAG system, index your knowledge base:

```bash
# Index default documents
python scripts/index_docs.py

# Index documents from a JSON file
python scripts/index_docs.py --file path/to/documents.json

# Run with test queries
python scripts/index_docs.py --test
```

### API Endpoints

- `GET /`: Health check
- `GET /health`: Detailed health status
- `GET /webhook/`: Facebook webhook verification
- `POST /webhook/`: Facebook webhook handler

### Testing Webhook Locally

Use ngrok to expose your local server:

```bash
# Install ngrok
npm install -g ngrok

# Expose local server
ngrok http 8000

# Use the HTTPS URL in Facebook webhook settings
```

## Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `FACEBOOK_APP_SECRET` | Facebook app secret | Yes |
| `FACEBOOK_PAGE_ACCESS_TOKEN` | Facebook page access token | Yes |
| `FACEBOOK_VERIFY_TOKEN` | Webhook verify token | Yes |
| `OPENAI_API_KEY` | OpenAI API key for LLM | Yes |
| `GOOGLE_SHEETS_ID` | Google Sheets ID | Yes |
| `GOOGLE_CREDENTIALS_FILE` | Path to Google credentials JSON | Yes |
| `DEBUG` | Enable debug mode | No |
| `LOG_LEVEL` | Logging level | No |

### Google Sheets Structure

The bot expects the following sheets:
- `UserMessages`: Logs user messages
- `BotResponses`: Logs bot responses
- `Orders`: Logs order information

## Development

### Adding New Features

1. **New Message Handlers**: Add to `app/handlers.py`
2. **New Models**: Add to `app/models.py`
3. **New API Routes**: Add to `app/main.py`
4. **Background Tasks**: Add to `app/workers.py`

### Testing

```bash
# Run tests
pytest

# Run with coverage
pytest --cov=app
```

## Deployment

### Production Deployment

1. Set up a production server (AWS, GCP, Azure)
2. Configure environment variables
3. Use Docker Compose for production:

```bash
docker-compose -f docker-compose.prod.yml up -d
```

### Monitoring

- Health check endpoint: `/health`
- Celery monitoring: Use Flower or Celery monitoring tools
- Logs: Check Docker logs or application logs

## Troubleshooting

### Common Issues

1. **Webhook Verification Failed**
   - Check `FACEBOOK_VERIFY_TOKEN` matches Facebook settings
   - Ensure webhook URL is accessible

2. **Google Sheets Access Denied**
   - Verify service account has access to the sheet
   - Check credentials file path

3. **OpenAI API Errors**
   - Verify API key is valid
   - Check API usage limits

4. **Celery Tasks Not Running**
   - Ensure Redis is running
   - Check Celery worker logs

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

MIT License - see LICENSE file for details.