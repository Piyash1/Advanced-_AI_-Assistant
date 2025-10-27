"""Enhanced AI Agent with advanced features"""
import os
import json
import sys
from datetime import datetime
from typing import Optional, Dict, Any
from dotenv import load_dotenv
import google.generativeai as genai
from config import AVAILABLE_MODELS, SYSTEM_PERSONAS


class AIAgent:
    """Advanced AI Agent with conversation history, streaming, and export capabilities"""
    
    def __init__(self, model: str = "flash", persona: str = "default", system_prompt: Optional[str] = None):
        load_dotenv()
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        genai.configure(api_key=api_key)
        self.model_name = model
        self.model = AVAILABLE_MODELS.get(model, AVAILABLE_MODELS["flash"])
        self.conversation_history = []
        self.persona = persona
        self.system_prompt = system_prompt or SYSTEM_PERSONAS.get(persona, SYSTEM_PERSONAS["default"])
        
        # Track statistics
        self.total_tokens = {"prompt": 0, "response": 0, "total": 0}
        
    def chat(self, message: str, stream: bool = False):
        """Send a message and get a response with conversation context"""
        # Build conversation context
        context = self.system_prompt + "\n\n"
        
        for entry in self.conversation_history:
            if entry["role"] == "user":
                context += f"User: {entry['content']}\n\n"
            else:
                context += f"Assistant: {entry['content']}\n\n"
        
        # Add current user message
        context += f"User: {message}\n\nAssistant:"
        
        try:
            model_instance = genai.GenerativeModel(self.model)
            response = model_instance.generate_content(context)
            
            if response.text:
                # Add to history
                self.conversation_history.append({"role": "user", "content": message})
                self.conversation_history.append({"role": "assistant", "content": response.text})
                
                # Track tokens
                if response.usage_metadata:
                    self.total_tokens["prompt"] += response.usage_metadata.prompt_token_count
                    self.total_tokens["response"] += response.usage_metadata.candidates_token_count
                    self.total_tokens["total"] += response.usage_metadata.total_token_count
                
                return response
        except Exception as e:
            print(f"Error: {e}", file=sys.stderr)
            return None
    
    def chat_stream(self, message: str) -> bool:
        """Stream chat response in real-time"""
        context = self.system_prompt + "\n\n"
        
        for entry in self.conversation_history:
            if entry["role"] == "user":
                context += f"User: {entry['content']}\n\n"
            else:
                context += f"Assistant: {entry['content']}\n\n"
        
        context += f"User: {message}\n\nAssistant:"
        
        try:
            model_instance = genai.GenerativeModel(self.model)
            stream = model_instance.generate_content(context, stream=True)
            
            response_text = ""
            for chunk in stream:
                if chunk.text:
                    print(chunk.text, end='', flush=True)
                    response_text += chunk.text
            
            print()  # New line after streaming
            
            if response_text:
                self.conversation_history.append({"role": "user", "content": message})
                self.conversation_history.append({"role": "assistant", "content": response_text})
                return True
            return False
        except Exception as e:
            print(f"\nError: {e}", file=sys.stderr)
            return False
    
    def get_stats(self) -> Dict[str, Any]:
        """Get conversation statistics"""
        return {
            "total_messages": len(self.conversation_history),
            "user_messages": len([m for m in self.conversation_history if m["role"] == "user"]),
            "assistant_messages": len([m for m in self.conversation_history if m["role"] == "assistant"]),
            "total_tokens": self.total_tokens,
            "model": self.model,
            "persona": self.persona
        }
    
    def save_conversation(self, filename: Optional[str] = None, format: str = "json") -> str:
        """Save conversation to file in specified format"""
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"conversation_{timestamp}.{format}"
        
        data = {
            "timestamp": datetime.now().isoformat(),
            "model": self.model,
            "persona": self.persona,
            "system_prompt": self.system_prompt,
            "stats": self.get_stats(),
            "history": self.conversation_history
        }
        
        if format == "json":
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        elif format == "markdown":
            self._export_markdown(filename, data)
        elif format == "txt":
            self._export_text(filename, data)
        else:
            raise ValueError(f"Unsupported format: {format}")
        
        print(f"✓ Conversation saved to {filename}")
        return filename
    
    def _export_markdown(self, filename: str, data: Dict[str, Any]):
        """Export conversation to Markdown format"""
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"# AI Agent Conversation\n\n")
            f.write(f"**Date:** {data['timestamp']}\n")
            f.write(f"**Model:** {data['model']}\n")
            f.write(f"**Persona:** {data['persona']}\n")
            f.write(f"**Total Messages:** {data['stats']['total_messages']}\n\n")
            f.write("---\n\n")
            
            for entry in data['history']:
                role = "**You:**" if entry['role'] == 'user' else "**AI:**"
                f.write(f"{role} {entry['content']}\n\n")
    
    def _export_text(self, filename: str, data: Dict[str, Any]):
        """Export conversation to plain text format"""
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"AI Agent Conversation - {data['timestamp']}\n")
            f.write(f"Model: {data['model']}\n")
            f.write(f"Persona: {data['persona']}\n")
            f.write(f"Total Messages: {data['stats']['total_messages']}\n")
            f.write("=" * 70 + "\n\n")
            
            for entry in data['history']:
                role = "You:" if entry['role'] == 'user' else "AI:"
                f.write(f"{role} {entry['content']}\n\n")
    
    def load_conversation(self, filename: str):
        """Load conversation from JSON file"""
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
            self.conversation_history = data.get("history", [])
            if "model" in data:
                self.model = data["model"]
            if "persona" in data:
                self.persona = data["persona"]
        print(f"✓ Conversation loaded from {filename}")
    
    def switch_model(self, model: str) -> bool:
        """Switch to a different model"""
        if model in AVAILABLE_MODELS:
            self.model_name = model
            self.model = AVAILABLE_MODELS[model]
            print(f"✓ Switched to model: {self.model}")
            return True
        else:
            print(f"✗ Invalid model. Available: {', '.join(AVAILABLE_MODELS.keys())}")
            return False
    
    def set_persona(self, persona: str) -> bool:
        """Change the system persona"""
        if persona in SYSTEM_PERSONAS:
            self.persona = persona
            self.system_prompt = SYSTEM_PERSONAS[persona]
            print(f"✓ Changed persona to: {persona}")
            return True
        else:
            print(f"✗ Invalid persona. Available: {', '.join(SYSTEM_PERSONAS.keys())}")
            return False
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
        print("✓ Conversation history cleared")
    
    def show_info(self):
        """Display current agent information"""
        stats = self.get_stats()
        print("\n" + "=" * 70)
        print("🤖 AI Agent Information")
        print("=" * 70)
        print(f"Model: {self.model}")
        print(f"Persona: {self.persona}")
        print(f"Total Messages: {stats['total_messages']}")
        print(f"Total Tokens: {self.total_tokens['total']}")
        print(f"  - Prompt Tokens: {self.total_tokens['prompt']}")
        print(f"  - Response Tokens: {self.total_tokens['response']}")
        print("=" * 70)

