"""
Setup script for OpenAI API key configuration.
Use this instead of hardcoding API keys in notebooks.
"""

import os
import openai

def setup_openai_api():
    """
    Set up OpenAI API key from environment variable or user input.
    This is the secure way to handle API keys.
    """
    
    # Try to get API key from environment variable first
    api_key = os.getenv('OPENAI_API_KEY')
    
    if not api_key:
        print("OpenAI API key not found in environment variables.")
        print("Please set OPENAI_API_KEY environment variable or enter manually:")
        api_key = input("Enter your OpenAI API key: ").strip()
    
    if not api_key:
        raise ValueError("OpenAI API key is required!")
    
    # Set the API key
    openai.api_key = api_key
    print("✅ OpenAI API key configured successfully!")
    return api_key

def get_api_key_securely():
    """
    Alternative method to get API key without storing in variables.
    """
    return setup_openai_api()

# Example usage for notebooks:
if __name__ == "__main__":
    # In your notebook, use:
    # from setup_api_key import setup_openai_api
    # setup_openai_api()
    
    setup_openai_api()