import ollama
import requests
from io import BytesIO

def analyze_url_image(url, prompt):
    print(f"--- Fetching image from: {url} ---")
    
    try:
        # 1. Download the image from the URL
        response = requests.get(url)
        response.raise_for_status() # Check if the download was successful
        
        # 2. Convert the image to bytes
        image_bytes = BytesIO(response.content).getvalue()

        # 3. Send the bytes directly to Gemma 3
        chat_response = ollama.chat(
            model='gemma3:12b-it-qat',
            messages=[{
                'role': 'user',
                'content': prompt,
                'images': [image_bytes] # Ollama accepts the raw bytes here
            }]
        )

        print("\nGemma 3 Analysis:")
        print(chat_response['message']['content'])

    except Exception as e:
        print(f"Error: {e}")

# Example usage
image_url = ""
analyze_url_image(image_url, "Summarize what you see in this image.")