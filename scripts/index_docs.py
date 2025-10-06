"""
Index FAQ/product documents to vector store
Script to populate the RAG system with knowledge base documents
"""

import os
import sys
import json
from pathlib import Path

# Add parent directory to path to import app modules
sys.path.append(str(Path(__file__).parent.parent))

from app.rag import rag_system
from app.models import RAGDocument

def load_faq_documents():
    """Load FAQ documents"""
    faq_docs = [
        {
            "content": "Our return policy allows returns within 30 days of purchase. Items must be in original condition with tags attached. Contact our support team to initiate a return.",
            "metadata": {"category": "returns", "type": "policy"},
            "source": "faq",
            "category": "returns"
        },
        {
            "content": "We offer free shipping on orders over $50. Standard shipping takes 3-5 business days. Express shipping (1-2 days) is available for an additional fee.",
            "metadata": {"category": "shipping", "type": "policy"},
            "source": "faq",
            "category": "shipping"
        },
        {
            "content": "You can track your order by entering your order number on our website or by contacting our support team. You'll receive tracking information via email once your order ships.",
            "metadata": {"category": "tracking", "type": "support"},
            "source": "faq",
            "category": "tracking"
        },
        {
            "content": "We accept all major credit cards (Visa, MasterCard, American Express), PayPal, and Apple Pay. All payments are processed securely through encrypted channels.",
            "metadata": {"category": "payment", "type": "policy"},
            "source": "faq",
            "category": "payment"
        },
        {
            "content": "Our customer support team is available Monday through Friday, 9 AM to 6 PM EST. You can reach us via email, phone, or live chat on our website.",
            "metadata": {"category": "support", "type": "contact"},
            "source": "faq",
            "category": "support"
        },
        {
            "content": "We offer a 1-year warranty on all electronic products and a 30-day satisfaction guarantee on all items. Extended warranties are available for purchase.",
            "metadata": {"category": "warranty", "type": "policy"},
            "source": "faq",
            "category": "warranty"
        }
    ]
    return faq_docs

def load_product_documents():
    """Load product information documents"""
    product_docs = [
        {
            "content": "Wireless Bluetooth Headphones - Premium sound quality with noise cancellation. Battery life up to 30 hours. Compatible with all devices. Price: $199.99",
            "metadata": {"product_id": "WH-001", "category": "electronics", "price": 199.99},
            "source": "products",
            "category": "electronics"
        },
        {
            "content": "Smart Fitness Tracker - Tracks steps, heart rate, sleep, and workouts. Water-resistant design. 7-day battery life. Price: $89.99",
            "metadata": {"product_id": "FT-002", "category": "fitness", "price": 89.99},
            "source": "products",
            "category": "fitness"
        },
        {
            "content": "Organic Cotton T-Shirt - Made from 100% organic cotton. Available in multiple colors and sizes. Machine washable. Price: $24.99",
            "metadata": {"product_id": "TS-003", "category": "clothing", "price": 24.99},
            "source": "products",
            "category": "clothing"
        },
        {
            "content": "Portable Phone Charger - 10000mAh capacity. Fast charging technology. Compatible with iPhone and Android. Includes USB-C and Lightning cables. Price: $39.99",
            "metadata": {"product_id": "PC-004", "category": "electronics", "price": 39.99},
            "source": "products",
            "category": "electronics"
        },
        {
            "content": "Stainless Steel Water Bottle - Insulated design keeps drinks cold for 24 hours or hot for 12 hours. BPA-free. Leak-proof cap. Price: $29.99",
            "metadata": {"product_id": "WB-005", "category": "accessories", "price": 29.99},
            "source": "products",
            "category": "accessories"
        }
    ]
    return product_docs

def load_company_documents():
    """Load company information documents"""
    company_docs = [
        {
            "content": "We are a leading e-commerce platform founded in 2020, specializing in high-quality consumer products. Our mission is to provide exceptional value and customer service.",
            "metadata": {"category": "about", "type": "company_info"},
            "source": "company",
            "category": "about"
        },
        {
            "content": "Our headquarters is located in San Francisco, California. We have distribution centers across the United States to ensure fast delivery to our customers.",
            "metadata": {"category": "location", "type": "company_info"},
            "source": "company",
            "category": "location"
        },
        {
            "content": "We are committed to sustainability and environmental responsibility. All our packaging is recyclable, and we offset our carbon footprint through verified programs.",
            "metadata": {"category": "sustainability", "type": "company_info"},
            "source": "company",
            "category": "sustainability"
        }
    ]
    return company_docs

def index_documents():
    """Index all documents to the vector store"""
    print("Starting document indexing...")
    
    # Load all document types
    all_documents = []
    all_documents.extend(load_faq_documents())
    all_documents.extend(load_product_documents())
    all_documents.extend(load_company_documents())
    
    print(f"Loaded {len(all_documents)} documents")
    
    # Add to vector store
    rag_system.add_documents(all_documents)
    
    print("Document indexing completed!")
    print(f"Total documents in vector store: {len(rag_system.documents)}")
    
    # Test search functionality
    print("\nTesting search functionality...")
    test_queries = [
        "What is your return policy?",
        "Do you have wireless headphones?",
        "How can I track my order?",
        "What payment methods do you accept?"
    ]
    
    for query in test_queries:
        print(f"\nQuery: {query}")
        results = rag_system.search_documents(query, top_k=2)
        for i, result in enumerate(results, 1):
            print(f"  {i}. Similarity: {result['similarity']:.3f}")
            print(f"     Content: {result['content'][:100]}...")

def load_documents_from_file(file_path: str):
    """Load documents from a JSON file"""
    try:
        with open(file_path, 'r') as f:
            documents = json.load(f)
        
        if isinstance(documents, list):
            rag_system.add_documents(documents)
            print(f"Loaded {len(documents)} documents from {file_path}")
        else:
            print(f"Invalid document format in {file_path}")
    except FileNotFoundError:
        print(f"File {file_path} not found")
    except json.JSONDecodeError:
        print(f"Invalid JSON format in {file_path}")

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Index documents to vector store")
    parser.add_argument("--file", help="Load documents from JSON file")
    parser.add_argument("--test", action="store_true", help="Run test queries after indexing")
    
    args = parser.parse_args()
    
    if args.file:
        load_documents_from_file(args.file)
    else:
        index_documents()
    
    if args.test:
        print("\nRunning additional test queries...")
        test_queries = [
            "Tell me about your company",
            "What products do you sell?",
            "How do I contact support?",
            "What are your shipping options?"
        ]
        
        for query in test_queries:
            print(f"\nQuery: {query}")
            response = rag_system.get_response(query)
            print(f"Response: {response}")