from .messenger import send_text_message


async def process_messaging_event(event):
    sender_id = event["sender"]["id"]
    # message
    if "message" in event:
        text = event["message"].get("text", "")
        # naive routing: order intent if contains "order", "buy", "want"
        if any(w in text.lower() for w in ["order", "buy", "i want", "add to cart"]):
            # start quick order flow
            await start_order_flow(sender_id, text)
        else:
            # answer via RAG or fallback
            reply = await answer_via_rag_or_fallback(text, sender_id)
            send_text_message(sender_id, reply)


async def start_order_flow(psid, initial_text):
    # simple confirm, then collect details — for brevity only skeleton shown
    send_text_message(
        psid, "Sure — what product would you like to order? (product name or SKU)")
    # after collecting (in practice you store session state and ask next questions)
