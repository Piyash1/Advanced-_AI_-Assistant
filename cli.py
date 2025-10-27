"""Command Line Interface for AI Agent"""
from agent import AIAgent
from config import AVAILABLE_MODELS, SYSTEM_PERSONAS, EXPORT_FORMATS


class CLIRunner:
    """Handles the CLI interaction and commands"""
    
    def __init__(self):
        self.agent = AIAgent()
        self.help_text = """
📖 Available Commands:
   exit, quit       - Exit the application
   stats            - Show conversation statistics
   info             - Show agent information (model, persona, tokens)
   save [format]    - Save conversation (json/markdown/txt)
   clear            - Clear conversation history
   reset            - Reset agent (clear history and stats)
   model <name>     - Switch model (flash/pro/flash-8b)
   persona <name>   - Change persona (default/developer/teacher/creative/analyst/mentor)
   help             - Show this help message

💡 Examples:
   save markdown    - Save as markdown format
   model pro        - Switch to Gemini Pro
   persona teacher  - Change to teacher persona
"""
    
    def run(self):
        """Start the interactive CLI session"""
        print("🤖 AI Agent - Enhanced Version")
        print("=" * 70)
        print("Type 'help' for available commands")
        print("=" * 70)
        
        while True:
            try:
                user_input = input("\nYou: ").strip()
                
                if not user_input:
                    continue
                
                # Handle commands
                if self._is_command(user_input):
                    self._handle_command(user_input)
                else:
                    # Regular chat
                    self._chat(user_input)
                    
            except KeyboardInterrupt:
                print("\n\nGoodbye! 👋")
                break
            except EOFError:
                print("\n\nGoodbye! 👋")
                break
    
    def _is_command(self, input_text: str) -> bool:
        """Check if input is a command"""
        commands = ['exit', 'quit', 'stats', 'save', 'clear', 'reset', 'model', 
                   'persona', 'help', 'info']
        return input_text.lower().split()[0] in commands
    
    def _handle_command(self, input_text: str):
        """Handle CLI commands"""
        parts = input_text.lower().split()
        cmd = parts[0]
        
        if cmd in ['exit', 'quit']:
            print("Goodbye! 👋")
            exit(0)
            
        elif cmd == 'stats':
            stats = self.agent.get_stats()
            print("\n📊 Conversation Statistics:")
            print(f"  Total messages: {stats['total_messages']}")
            print(f"  User messages: {stats['user_messages']}")
            print(f"  Assistant messages: {stats['assistant_messages']}")
            
        elif cmd == 'info':
            self.agent.show_info()
            
        elif cmd == 'save':
            format_type = parts[1] if len(parts) > 1 else 'json'
            if format_type in EXPORT_FORMATS:
                self.agent.save_conversation(format=format_type)
            else:
                print(f"✗ Invalid format. Available: {', '.join(EXPORT_FORMATS)}")
                
        elif cmd == 'clear':
            self.agent.clear_history()
            
        elif cmd == 'reset':
            self.agent.conversation_history = []
            self.agent.total_tokens = {"prompt": 0, "response": 0, "total": 0}
            print("✓ Agent reset successfully")
            
        elif cmd == 'model':
            if len(parts) > 1:
                self.agent.switch_model(parts[1])
            else:
                print(f"Available models: {', '.join(AVAILABLE_MODELS.keys())}")
                
        elif cmd == 'persona':
            if len(parts) > 1:
                self.agent.set_persona(parts[1])
            else:
                print(f"Available personas: {', '.join(SYSTEM_PERSONAS.keys())}")
                
        elif cmd == 'help':
            print(self.help_text)
    
    def _chat(self, message: str):
        """Handle regular chat messages"""
        print("\n🤖 AI:", end=" ")
        response = self.agent.chat(message)
        
        if response:
            print(response.text)
            
            # Show token usage
            if response.usage_metadata:
                print(f"\n📊 Tokens: {response.usage_metadata.prompt_token_count} prompt + "
                      f"{response.usage_metadata.candidates_token_count} response")
        else:
            print("Failed to get response. Please try again.")

