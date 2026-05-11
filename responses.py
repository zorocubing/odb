import requests
import json


# Set up the base URL for the local Ollama API
url = "http://127.0.0.1:11434/api/chat"

context = [{"role": "system", "content": "You are a helpful assistant called Codex. Never send messages longer than 2000 words. If the message is that long, please make it more concise. Type in small letters and don't caps anything."}]

def get_response(user_input):
   context.append({"role": "user", "content": user_input})
   # Define the payload (your input prompt)
   payload = {
       "model": "gemma4:e4b",  # Replace with your actual model name
       "messages": context,
       "temperature": 0.8
   }


   # Send the HTTP POST request
   response = requests.post(url, json=payload, stream=True)


   # Check the response status
   if response.status_code == 200:
       collected_content = ""
       for line in response.iter_lines(decode_unicode=True):
           if line:
               try:
                   json_data = json.loads(line)
                   if "message" in json_data and "content" in json_data["message"]:
                       collected_content += json_data["message"]["content"]
               except json.JSONDecodeError:
                   print(f"\nFailed to parse line: {line}")
       # Output all at once
       print(collected_content)
       return collected_content
   else:
       print(f"Error: {response.status_code}")
       print(response.text)