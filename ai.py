import google.generativeai as genai
import os

# Replace with your actual API key
genai.configure()

print("Checking available models for your API key...\n")

try:
    # Fetch and filter models that support 'generateContent'
    available_models = [
        m for m in genai.list_models()
        if 'generateContent' in m.supported_generation_methods
    ]

    if not available_models:
        print("No generative models found. Check if your API key is restricted.")
    else:
        print(f"{'Model Name':<30} | {'Display Name'}")
        print("-" * 60)
        for model in available_models:
            # We strip 'models/' from the name for a cleaner look
            print(f"{model.name:<30} | {model.display_name}")

except Exception as e:
    print(f"An error occurred: {e}")
