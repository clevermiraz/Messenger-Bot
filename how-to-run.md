     4 │# In another terminal, expose your local server
     5 │ngrok http 8000

Copy the HTTPS URL (e.g., https://abc123.ngrok.io) and use it in Facebook webhook settings.

**Step 8: Update Facebook Webhook Settings**

1. Go back to Facebook Developer Console
2. Update webhook URL to: https://your-ngrok-url.ngrok.io/webhook/
3. Use the same verify token from your .env file
4. Test the webhook

**Step 9: Test Your Bot**

1. Send a message to your Facebook page
2. Check the terminal for incoming messages
3. Verify responses are being sent back

**Step 10: Index Knowledge Base (Optional)**

     1 │# Index FAQ and product documents
     2 │python scripts/index_docs.py

🔧 **Quick Commands Summary**

     1 │# Install dependencies
     2 │pip install -r requirements.txt
     3 │
     4 │# Run the bot
     5 │python run.py
     6 │
     7 │# Expose for testing (in another terminal)
     8 │ngrok http 8000
     9 │
    10 │# Index documents (optional)
    11 │python scripts/index_docs.py

📁 **Project Structure (Minimal)**

     1 │messenger-bot/
     2 │├── app/
     3 ││   ├── main.py          # FastAPI app
     4 ││   ├── config.py        # Configuration
     5 ││   ├── fb_webhook.py    # Facebook webhook handler
     6 ││   ├── messenger.py      # Send messages
     7 ││   ├── handlers.py       # Message handlers
     8 ││   ├── orders.py         # Order management
     9 ││   ├── sheets.py         # Google Sheets integration
    10 ││   ├── rag.py           # AI responses
    11 ││   └── models.py        # Data models
    12 │├── scripts/
    13 ││   └── index_docs.py    # Index knowledge base
    14 │├── requirements.txt     # Dependencies
    15 │├── .env               # Environment variables
    16 │└── run.py             # Simple run script

🚨 **Troubleshooting**

1. Webhook verification fails: Check your verify token matches
2. Messages not received: Ensure webhook URL is HTTPS and accessible
3. OpenAI errors: Verify API key is correct and has credits
4. Google Sheets errors: Check credentials.json and sheet permissions

🎯 **What Your Bot Can Do**

• ✅ Respond to customer queries using AI
• ✅ Handle order creation and tracking
• ✅ Log conversations to Google Sheets
• ✅ Support order status lifecycle (Pending → Processing → Shipping → Completed)
• ✅ Send rich messages with buttons and quick replies

Your bot is now ready to handle customer support for your e-commerce business! 🎉

⬢ To-do All done
☒ Provide step-by-step setup and run instructions

Perfect! I've created a minimal MVP version of your messenger bot and provided complete step-by-step instructions. The codebase is now simplified and
ready to run with just the essential features:
Key Features Included:
• ✅ Facebook Messenger integration
• ✅ OpenAI-powered AI responses
• ✅ Order management with status lifecycle
• ✅ Google Sheets integration for logging
• ✅ Simple webhook handling
• ✅ Minimal dependencies

To get started immediately:

1. Run pip install -r requirements.txt
2. Configure your .env file with actual API keys
3. Run python run.py
4. Use ngrok to expose your local server for Facebook webhook testing

The bot will handle customer queries, manage orders, and log everything to Google Sheets as requested. You can easily extend it later with additional
features like multi-language support, analytics dashboard, and e-commerce platform integrations.
