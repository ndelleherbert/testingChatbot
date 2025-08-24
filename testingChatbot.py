
from fastapi import FastAPI

from main1 import Request_Chat

app = FastAPI(title="Chatbot API", )

inventory = {
    "Laptop": {"price": 150000, "Quantity": 5},
    "Calculator": {"price": 2000, "Quantity": 10},
    "Pen": {"price": 100, "Quantity": 20}
}




#pip install fastapi python-telegram-bot uvicorn


@app.get("/chatbot")
async def chats():
    return {"Hello Herbert"}


@app.post("/chatbot")
async def chat(request: Request_Chat):
    my_message = request.message.lower()
    response = "Sorry, i didn't understand your request."

    # checking inventory of items
    for item in inventory:
        if item.lower() in my_message:
            if "price" in my_message:
                response = f"The price of {item} is {inventory[item]['price']}."
            elif "quantity" in my_message:
                response = f"The quantity of {item} is {inventory[item]['Quantity']}."
            else:
                response = f"{item} is available with price {inventory[item]['price']} and quantity {inventory[item]['Quantity']}."
            break
    return {"response": response}


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}
