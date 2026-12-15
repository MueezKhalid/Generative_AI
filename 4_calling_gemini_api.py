# !pip install -q google-genai  to install google gemini library to use it

# os library to interact with operating system and with environment variable
import os
# to use getpass() functiontion
from getpass import getpass
# To use Google's Generative AI SDK software development kit to communicate with Gemini models.
from google import genai
# to use pre defined classes used by the google sdk
from google.genai import types

# just getting api key without showing
gem_api_key = getpass("ENTER YOUR API KEY: ")

# storing api key in enviornment variable so that google sdk can interact with it
os.environ["GEMINI_API_KEY"] = gem_api_key

# genai is giving me google generative AI access 
# and making client object 
client = genai.Client()

# deciding model
model = "gemini-3.8-flash"

# getting response
response = client.models.generate_content(
    model = model,
    config = types.GenerateContentConfig(
        system_instruction = "just give one line answer"
    ),
    contents = "what is generative AI?"
)
print(response.text)
print(response.model_version)
print(response.response_id)
print(response.candidates)
print(response.usage_metadata)