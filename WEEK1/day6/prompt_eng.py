import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("API KEY not found")
client=Groq(api_key=my_api_key)
model="llama-3.3-70b-versatile"
def llm_ans(prompt):
    message={
        "role":"user",
        "content":prompt
    }
    messages=[message]
    response=client.chat.completions.create(model=model,messages=messages)
    ans=response.choices[0].message.content
    return ans
bad_prompt="""
#ROLE
you are support assistant at laptop service centre

#TASK
You have to classify this issue in a category

#CONSTRAINT
You have to classify the issue into one of the three categories namely billing,technical, return

#OUTPUT FORMAT
Your answer should be in 1 word and it should be from one the categories given above

#EXAMPLE
For instance if a user wants a refund then the category is return

#FALLBACK
if the issue is not related to any of the categories present in the constraint then the answer should be other

this is a user complaint:
my laptop is not working properly

"""
print(llm_ans(bad_prompt))