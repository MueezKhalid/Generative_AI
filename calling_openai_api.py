##!pip install -q openai command to install openai library 

# this is python's inbuilt library 
import os 
# to use getpass function to hide api key when entering
from getpass import getpass 
# to call model
from openai import OpenAI

# function from getpass 
# it is just like input() but it did not show what we enter like input()
Open_Api_Key = getpass("PLEASE ENETER YOUR API: ")

# i made enviorment variable so that openai directly can read API from this enviornment variable 
os.environ["OPENAI_API_KEY"] = Open_Api_Key

# i make an object of OpenAI class (basically client is just a software component to communicate between my application and the external service)
client = OpenAI()
# which model im gonna use
MODEL = "gpt-6-luna"

# its the object named response to catch the answer from model
response = client.responses.create(
    model = MODEL,
    instructions = "just answer at beginner level",
    input = "define generative AI",
    #temperature = 0.1,
    #top_p = 0.9,
    max_output_tokens = 100,
    reasoning = {"effort":"none"},
    text = {"verbosity": "low"}
)

#it will print whole object including meta data
#respose

# printing response specific data instead of whole object
print(response.model)
print(response.output_text)
print(response.id)

