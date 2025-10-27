"""Configuration module for AI Agent"""

# Available Gemini models
AVAILABLE_MODELS = {
    "flash": "gemini-2.5-flash",
    "pro": "gemini-2.5-pro",
    "flash-8b": "gemini-2.0-flash-exp",
}

# System personas
SYSTEM_PERSONAS = {
    "default": "You are a helpful AI assistant.",
    "developer": "You are an expert software developer. Help with coding questions and explain technical concepts clearly.",
    "teacher": "You are a patient and knowledgeable teacher. Explain concepts in simple terms and provide examples.",
    "creative": "You are a creative writer and thinker. Provide imaginative and engaging responses.",
    "analyst": "You are a data analyst and researcher. Provide detailed analysis and insights.",
    "mentor": "You are a professional mentor. Provide guidance, advice, and support.",
}

# Export formats
EXPORT_FORMATS = ["json", "markdown", "txt"]

# Default settings
DEFAULT_MODEL = "flash"
DEFAULT_PERSONA = "default"
DEFAULT_STREAMING = False

