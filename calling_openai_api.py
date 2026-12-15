##!pip install -q openai command to install openai library 

# this is python's inbuilt library 
import os 
# to use getpass function to hide api key when entering
from getpass import getpass 
# to call model
from openai import OpenAI

Open_Api_Key = getpass("PLEASE ENETER YOUR API: ")

os.environ["API_KEY"] = Open_Api_Key
