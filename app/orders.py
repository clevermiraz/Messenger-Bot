"""
Order model and order operations
Handle order creation, tracking, and management
"""

from typing import Dict, List, Any, Optional
from datetime import datetime
from app.models import Order, OrderItem, CustomerInfo
from app.sheets import sheets_manager

class OrderManager:
    def __init__(self):
        self.orders: Dict[str, Order] = {}
    
    def create_order(self, user_id: str, items: List[Dict[str, Any]], 
                    customer_info: Optional[CustomerInfo] = None) -> Order:
        """Create a new order"""
        order_id = self._generate_order_id()
        
        # Convert items to OrderItem objects
        order_items = []
        total_amount = 0
        
        for item_data in items:
            item = OrderItem(
                product_id=item_data.get('product_id'),
                name=item_data.get('name'),
                quantity=item_data.get('quantity', 1),
                price=item_data.get('price', 0)
            )
            order_items.append(item)
            total_amount += item.price * item.quantity
        
        # Create order
        order = Order(
            order_id=order_id,
            user_id=user_id,
            items=order_items,
            total_amount=total_amount,
            status="pending",
            customer_info=customer_info,
            created_at=datetime.now()
        )
        
        # Store order
        self.orders[order_id] = order
        
        # Log to sheets
        self._log_order_to_sheets(order)
        
        return order
    
    def get_order(self, order_id: str) -> Optional[Order]:
        """Get order by ID"""
        return self.orders.get(order_id)
    
    def get_user_orders(self, user_id: str) -> List[Order]:
        """Get all orders for a user"""
        return [order for order in self.orders.values() if order.user_id == user_id]
    
    def update_order_status(self, order_id: str, status: str) -> bool:
        """Update order status"""
        if order_id in self.orders:
            self.orders[order_id].status = status
            self.orders[order_id].updated_at = datetime.now()
            
            # Update in sheets
            self._update_order_in_sheets(order_id, status)
            return True
        return False
    
    def cancel_order(self, order_id: str) -> bool:
        """Cancel an order"""
        return self.update_order_status(order_id, "cancelled")
    
    def complete_order(self, order_id: str) -> bool:
        """Mark order as completed"""
        return self.update_order_status(order_id, "completed")
    
    def _generate_order_id(self) -> str:
        """Generate unique order ID"""
        import uuid
        return f"ORD-{uuid.uuid4().hex[:8].upper()}"
    
    def _log_order_to_sheets(self, order: Order):
        """Log order to Google Sheets"""
        order_data = {
            'user_id': order.user_id,
            'order_id': order.order_id,
            'status': order.status,
            'total_amount': order.total_amount,
            'items': ', '.join([f"{item.name} x{item.quantity}" for item in order.items]),
            'customer_info': order.customer_info.dict() if order.customer_info else None
        }
        
        from app.sheets import log_order
        log_order(order_data)
    
    def _update_order_in_sheets(self, order_id: str, status: str):
        """Update order status in sheets"""
        # Find row by order_id
        row_index = sheets_manager.find_row_by_value("Orders", "C", order_id)
        if row_index:
            # Get current row data
            data = sheets_manager.read_range("Orders", f"A{row_index}:G{row_index}")
            if data and len(data) > 0:
                row_data = data[0]
                # Update status (column D)
                if len(row_data) > 3:
                    row_data[3] = status
                    sheets_manager.update_row("Orders", row_index, row_data)
    
    def format_order_summary(self, order: Order) -> str:
        """Format order for display"""
        summary = f"""
📦 **Order #{order.order_id}**

🛍️ **Items:**
"""
        
        for item in order.items:
            summary += f"• {item.name} x{item.quantity} - ${item.price * item.quantity:.2f}\n"
        
        summary += f"""
💰 **Total: ${order.total_amount:.2f}**
📊 **Status: {order.status.title()}**
📅 **Created: {order.created_at.strftime('%Y-%m-%d %H:%M')}**
"""
        
        if order.customer_info:
            summary += f"""
👤 **Customer Info:**
• Name: {order.customer_info.name}
• Email: {order.customer_info.email}
• Phone: {order.customer_info.phone}
"""
        
        return summary
    
    def get_order_status_message(self, order_id: str) -> str:
        """Get formatted order status message"""
        order = self.get_order(order_id)
        if not order:
            return "❌ Order not found. Please check your order ID."
        
        status_emoji = {
            "pending": "⏳",
            "processing": "🔄",
            "shipped": "🚚",
            "delivered": "✅",
            "cancelled": "❌"
        }
        
        emoji = status_emoji.get(order.status, "📦")
        
        return f"""
{emoji} **Order Status Update**

Order #{order_id}
Status: {order.status.title()}

{self.format_order_summary(order)}
"""

# Global instance
order_manager = OrderManager()