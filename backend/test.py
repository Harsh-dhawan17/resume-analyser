import google.generativeai as genai

# Configure API key (either from env or hardcoded for testing)
genai.configure(api_key="AIzaSyDzmnw3TdBsXZdVIwzdQ8Y9jP93pgrDbf4")  # or use from .env via dotenv

# List all available models
for model in genai.list_models():
    print(model.name, "|", model.supported_generation_methods)
