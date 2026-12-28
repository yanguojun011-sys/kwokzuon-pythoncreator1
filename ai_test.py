
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

forklifts = [
    {"brand": "HELT", "monthly_rent": 11000000, "status": "rented"},
    {"brand": "Toyota", "monthly_rent": 15000000, "status": "available"},
    {"brand": "Hangcha", "monthly_rent": 13000000, "status": "rented"},
    {"brand": "Komatsu", "monthly_rent": 12000000, "status": "available"}
]

conversaton_history =[]
while True:
    question = input("ask fleetbridge ai:")

    if question.lower() == "exit":
       print("Goodbye!")
       break
    prompt = f""" 
       You are FleetBridge AI, a forklift rental assistant.
    
    company data:
    {forklifts}

    user question:
    {question}
    
     Answer based on the company data.
    Do not invent information.
    """
    conversaton_history.append({
        "role": "user",
        "content": prompt
    })

    response = client.chat.completions.create(
            model= "gemini-3.5-flash-lite",
            messages=conversaton_history
            )
    answer = response.choices[0].message.content

    conversaton_history.append({
        "role": "assistant",
        "conten": answer
    })    

    print(answer)
    
