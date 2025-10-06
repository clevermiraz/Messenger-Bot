"""
Retrieval-Augmented Generation (RAG) implementation
Vector store integration and LLM prompt logic
"""

import os
import json
from typing import List, Dict, Any, Optional
from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import openai
from app.config import settings

class RAGSystem:
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.vector_store_path = settings.vector_store_path
        self.documents = []
        self.embeddings = None
        self.openai_client = None
        
        # Initialize OpenAI client
        if settings.openai_api_key:
            openai.api_key = settings.openai_api_key
            self.openai_client = openai
        
        # Load existing vector store
        self._load_vector_store()
    
    def _load_vector_store(self):
        """Load existing vector store from disk"""
        try:
            if os.path.exists(self.vector_store_path):
                with open(self.vector_store_path, 'r') as f:
                    data = json.load(f)
                    self.documents = data.get('documents', [])
                    self.embeddings = np.array(data.get('embeddings', []))
                print(f"Loaded {len(self.documents)} documents from vector store")
        except Exception as e:
            print(f"Error loading vector store: {e}")
            self.documents = []
            self.embeddings = None
    
    def _save_vector_store(self):
        """Save vector store to disk"""
        try:
            os.makedirs(os.path.dirname(self.vector_store_path), exist_ok=True)
            
            data = {
                'documents': self.documents,
                'embeddings': self.embeddings.tolist() if self.embeddings is not None else []
            }
            
            with open(self.vector_store_path, 'w') as f:
                json.dump(data, f)
        except Exception as e:
            print(f"Error saving vector store: {e}")
    
    def add_documents(self, documents: List[Dict[str, Any]]):
        """Add documents to the vector store"""
        for doc in documents:
            if 'content' not in doc:
                continue
            
            # Generate embedding
            embedding = self.model.encode(doc['content'])
            
            # Add to store
            self.documents.append(doc)
            
            if self.embeddings is None:
                self.embeddings = embedding.reshape(1, -1)
            else:
                self.embeddings = np.vstack([self.embeddings, embedding.reshape(1, -1)])
        
        # Save to disk
        self._save_vector_store()
        print(f"Added {len(documents)} documents to vector store")
    
    def search_documents(self, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        """Search for relevant documents"""
        if not self.documents or self.embeddings is None:
            return []
        
        # Generate query embedding
        query_embedding = self.model.encode(query).reshape(1, -1)
        
        # Calculate similarities
        similarities = cosine_similarity(query_embedding, self.embeddings)[0]
        
        # Get top-k most similar documents
        top_indices = np.argsort(similarities)[::-1][:top_k]
        
        results = []
        for idx in top_indices:
            if similarities[idx] > 0.1:  # Minimum similarity threshold
                doc = self.documents[idx].copy()
                doc['similarity'] = float(similarities[idx])
                results.append(doc)
        
        return results
    
    def generate_response(self, query: str, context_docs: List[Dict[str, Any]], 
                         user_id: str = None) -> str:
        """Generate response using LLM with retrieved context"""
        if not self.openai_client:
            return self._fallback_response(query, context_docs)
        
        # Prepare context
        context = "\n\n".join([doc['content'] for doc in context_docs])
        
        # Create prompt
        prompt = f"""
You are a helpful customer service assistant for an e-commerce platform. 
Answer the user's question based on the provided context.

Context:
{context}

User Question: {query}

Instructions:
- Provide accurate, helpful information based on the context
- If the context doesn't contain relevant information, say so politely
- Be conversational and friendly
- Keep responses concise but informative
- If asked about products, provide specific details from the context

Response:
"""
        
        try:
            response = self.openai_client.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful customer service assistant."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
        
        except Exception as e:
            print(f"Error generating LLM response: {e}")
            return self._fallback_response(query, context_docs)
    
    def _fallback_response(self, query: str, context_docs: List[Dict[str, Any]]) -> str:
        """Fallback response when LLM is not available"""
        if not context_docs:
            return "I don't have enough information to answer that question. Please contact our support team for assistance."
        
        # Simple response based on context
        response = "Based on the information I have:\n\n"
        for i, doc in enumerate(context_docs[:2], 1):
            response += f"{i}. {doc['content'][:200]}...\n\n"
        
        response += "For more detailed information, please contact our support team."
        return response
    
    def get_response(self, query: str, user_id: str = None) -> str:
        """Main method to get RAG response"""
        # Search for relevant documents
        relevant_docs = self.search_documents(query)
        
        # Generate response
        response = self.generate_response(query, relevant_docs, user_id)
        
        return response

# Global instance
rag_system = RAGSystem()

# Convenience function
async def get_rag_response(query: str, user_id: str = None) -> str:
    """Get RAG response for a query"""
    return rag_system.get_response(query, user_id)