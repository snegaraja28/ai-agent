import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from transformers import pipeline
import json
from datetime import datetime
 
# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
 
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')
 
 
class AIAgent:
    """Main AI Agent class for chatbot functionality"""
    
    def __init__(self):
        """Initialize the AI Agent with necessary models"""
        print("⏳ Loading AI models... (first time may take 1-2 minutes)")
        
        # Load the text generation pipeline for general conversation
        # Using FLAN-T5 Small - lightweight and free
        self.chat_pipeline = pipeline(
            "text2text-generation",
            model="google/flan-t5-small"
        )
        
        print("✅ Models loaded successfully!")
        
        # Knowledge base for common questions (instant responses)
        self.knowledge_base = {
            "hello": "Hello! I'm an AI Assistant. How can I help you today?",
            "hi": "Hi there! What can I do for you?",
            "how are you": "I'm doing great, thank you for asking! How can I assist you?",
            "what is ai": "AI (Artificial Intelligence) is the simulation of human intelligence by machines. It involves learning from data, recognizing patterns, and making decisions.",
            "who are you": "I'm an AI Assistant built to help answer your questions! I use open-source AI models.",
            "bye": "Goodbye! Have a great day!",
            "thank you": "You're welcome! Happy to help!",
            "thanks": "My pleasure! Feel free to ask more questions.",
            "tell me a joke": "Why did the AI go to school? To improve its learning algorithms! 😄",
            "what can you do": "I can answer questions, have conversations, provide information, and help with various topics!",
        }
        
        # Conversation history for context
        self.conversation_history = []
        self.context_window = 5  # Remember last 5 interactions
    
    def process_input(self, user_input):
        """Process user input and generate response"""
        
        # Add to conversation history
        self.conversation_history.append({
            "user": user_input,
            "timestamp": datetime.now().isoformat()
        })
        
        # Keep only recent context
        if len(self.conversation_history) > self.context_window:
            self.conversation_history = self.conversation_history[-self.context_window:]
        
        # Check knowledge base first (instant responses)
        lower_input = user_input.lower().strip()
        for key, response in self.knowledge_base.items():
            if key in lower_input:
                return response, "Knowledge Base"
        
        # If not in knowledge base, use the language model
        try:
            # Use FLAN-T5 for general conversation
            response = self.chat_pipeline(user_input, max_length=100)[0]['generated_text']
            return response, "Language Model"
        except Exception as e:
            return "I'm having trouble understanding that. Could you rephrase?", "Error Handler"
    
    def get_conversation_history(self):
        """Return the conversation history"""
        return self.conversation_history
    
    def clear_history(self):
        """Clear the conversation history"""
        self.conversation_history = []
 
