"""
Celery worker tasks (optional)
Background tasks for processing orders, sending notifications, etc.
"""

from celery import Celery
from app.config import settings
from app.messenger import messenger
from app.orders import order_manager
from app.sheets import sheets_manager

# Initialize Celery
celery_app = Celery(
    'messenger_bot',
    broker=settings.celery_broker_url,
    backend=settings.celery_result_backend
)

# Celery configuration
celery_app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
)

@celery_app.task
def send_order_confirmation(user_id: str, order_id: str):
    """Send order confirmation message"""
    try:
        order = order_manager.get_order(order_id)
        if order:
            message = f"""
✅ **Order Confirmed!**

Thank you for your order #{order_id}

We've received your order and will process it shortly. You'll receive updates as your order progresses.

{order_manager.format_order_summary(order)}

📞 Need help? Contact our support team anytime!
            """
            messenger.send_text_message(user_id, message)
            return True
    except Exception as e:
        print(f"Error sending order confirmation: {e}")
        return False

@celery_app.task
def send_order_update(user_id: str, order_id: str, status: str):
    """Send order status update"""
    try:
        message = order_manager.get_order_status_message(order_id)
        messenger.send_text_message(user_id, message)
        return True
    except Exception as e:
        print(f"Error sending order update: {e}")
        return False

@celery_app.task
def process_order_fulfillment(order_id: str):
    """Process order fulfillment (background task)"""
    try:
        order = order_manager.get_order(order_id)
        if not order:
            return False
        
        # Simulate order processing
        import time
        time.sleep(2)  # Simulate processing time
        
        # Update order status
        order_manager.update_order_status(order_id, "processing")
        
        # Send update to user
        send_order_update.delay(order.user_id, order_id, "processing")
        
        # Simulate shipping after some time
        time.sleep(5)
        order_manager.update_order_status(order_id, "shipped")
        send_order_update.delay(order.user_id, order_id, "shipped")
        
        return True
    except Exception as e:
        print(f"Error processing order fulfillment: {e}")
        return False

@celery_app.task
def send_daily_summary():
    """Send daily summary to admin"""
    try:
        # Get orders from today
        from datetime import datetime, timedelta
        today = datetime.now().date()
        
        # This would typically query a database
        # For now, we'll use the in-memory orders
        today_orders = []
        for order in order_manager.orders.values():
            if order.created_at.date() == today:
                today_orders.append(order)
        
        summary = f"""
📊 **Daily Summary - {today}**

📦 Orders Today: {len(today_orders)}
💰 Total Revenue: ${sum(order.total_amount for order in today_orders):.2f}

📋 Recent Orders:
"""
        
        for order in today_orders[-5:]:  # Last 5 orders
            summary += f"• #{order.order_id} - ${order.total_amount:.2f} - {order.status}\n"
        
        # Send to admin (you'd need to configure admin user ID)
        admin_user_id = "ADMIN_USER_ID"  # Configure this
        messenger.send_text_message(admin_user_id, summary)
        
        return True
    except Exception as e:
        print(f"Error sending daily summary: {e}")
        return False

@celery_app.task
def cleanup_old_data():
    """Clean up old data and logs"""
    try:
        # This would typically clean up old logs, temporary files, etc.
        print("Cleaning up old data...")
        return True
    except Exception as e:
        print(f"Error cleaning up old data: {e}")
        return False

# Periodic tasks
from celery.schedules import crontab

celery_app.conf.beat_schedule = {
    'daily-summary': {
        'task': 'app.workers.send_daily_summary',
        'schedule': crontab(hour=18, minute=0),  # 6 PM daily
    },
    'cleanup-data': {
        'task': 'app.workers.cleanup_old_data',
        'schedule': crontab(hour=2, minute=0),  # 2 AM daily
    },
}