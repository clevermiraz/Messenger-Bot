"""
Pydantic models for data validation and serialization
"""

from typing import List, Optional, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field

class CustomerInfo(BaseModel):
    """Customer information model"""
    name: str
    email: str
    phone: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    zip_code: Optional[str] = None
    country: Optional[str] = None

class OrderItem(BaseModel):
    """Order item model"""
    product_id: str
    name: str
    quantity: int = Field(ge=1)
    price: float = Field(ge=0)
    
    @property
    def total_price(self) -> float:
        return self.price * self.quantity

class Order(BaseModel):
    """Order model"""
    order_id: str
    user_id: str
    items: List[OrderItem]
    total_amount: float = Field(ge=0)
    status: str = Field(default="pending")
    customer_info: Optional[CustomerInfo] = None
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: Optional[datetime] = None
    notes: Optional[str] = None

class UserMessage(BaseModel):
    """User message model"""
    user_id: str
    text: Optional[str] = None
    attachments: List[Dict[str, Any]] = Field(default_factory=list)
    timestamp: Optional[str] = None
    message_id: Optional[str] = None

class ConversationState(BaseModel):
    """Conversation state model"""
    user_id: str
    current_flow: str = "general"
    flow_data: Dict[str, Any] = Field(default_factory=dict)
    last_interaction: datetime = Field(default_factory=datetime.now)
    context: Dict[str, Any] = Field(default_factory=dict)

class Product(BaseModel):
    """Product model"""
    product_id: str
    name: str
    description: str
    price: float = Field(ge=0)
    category: str
    image_url: Optional[str] = None
    in_stock: bool = True
    stock_quantity: int = Field(ge=0, default=0)

class FAQ(BaseModel):
    """FAQ model"""
    question: str
    answer: str
    category: str
    tags: List[str] = Field(default_factory=list)

class SupportTicket(BaseModel):
    """Support ticket model"""
    ticket_id: str
    user_id: str
    subject: str
    description: str
    status: str = Field(default="open")
    priority: str = Field(default="medium")
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: Optional[datetime] = None
    assigned_to: Optional[str] = None

class WebhookEvent(BaseModel):
    """Webhook event model"""
    object: str
    entry: List[Dict[str, Any]]

class MessageEvent(BaseModel):
    """Message event model"""
    sender: Dict[str, str]
    recipient: Dict[str, str]
    timestamp: int
    message: Optional[Dict[str, Any]] = None
    postback: Optional[Dict[str, Any]] = None
    delivery: Optional[Dict[str, Any]] = None
    read: Optional[Dict[str, Any]] = None

class QuickReply(BaseModel):
    """Quick reply model"""
    content_type: str = "text"
    title: str
    payload: str
    image_url: Optional[str] = None

class Button(BaseModel):
    """Button model"""
    type: str = "postback"
    title: str
    payload: Optional[str] = None
    url: Optional[str] = None

class TemplateElement(BaseModel):
    """Template element model"""
    title: str
    subtitle: Optional[str] = None
    image_url: Optional[str] = None
    buttons: List[Button] = Field(default_factory=list)

class RAGDocument(BaseModel):
    """RAG document model"""
    content: str
    metadata: Dict[str, Any] = Field(default_factory=dict)
    source: Optional[str] = None
    category: Optional[str] = None

class APIResponse(BaseModel):
    """Generic API response model"""
    success: bool
    message: str
    data: Optional[Dict[str, Any]] = None
    error: Optional[str] = None