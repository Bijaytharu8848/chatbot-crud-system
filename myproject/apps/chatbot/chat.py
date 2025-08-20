from fastapi  import APIRouter
from .. import schemas
from fastapi import APIRouter





router = APIRouter(
    tags=['chatbot']
)




def get_bot_response(user_message):
    message = user_message.lower()
  
    # greeting
        
    if "hello" in message or "hi" in message:

        return "Hello!  Welcome to our store. How can I assist you today?"
    
    #product related
    elif "product" in message or "item" in message:
        return "We have a wide range of products . Do you want electronics, cloths?"
    
    elif "electronics" in message :
        return "We have  electronics devices like mobile,phone"
    
    elif "cloths" in message :
        return "We have  clothing like shoes,tshirt,pants,vest "
    
    
    elif "price" in message or "cost" in message:
        return "Could you please tell me which product you are asking about? "
    
    elif "shoe" in message or "shoes " in message:
        return "price of shoes start from Rs 800 to 2000"
    
    elif "tshirt" in message or "vest " in message:
        return "price of tshirt or vest start from Rs 500 to 2000"
    
    elif "pants" in message or "jeans " in message:
        return "price of pants start from Rs 800 to 2000"
    
    elif "mobile" in message or "phone " in message:
        return "price of phone or mobile start from Rs 10000 to 25000"


    # Payment related
    elif "payment" in message or "pay" in message:
        return "We accept  e-wallets and cash on delivery . Which one would you prefer?"

    # Return / refund
    elif "return" in message:
        return "You can request a return within 7 days of delivery . Do you want me to guide you through the process of retun?"

    elif "refund" in message:
        return "Refunds are processed within 3-5  days after a successful return ."
    
    elif "i paid it" in message:
        return " thank you for shopping with us ! please visit our online store again, we will be happy to serve you!"

    else:
        return "Sorry!  I didn’t understand that. You can ask me about products, prices, orders, payments, or returns."




@router.post('/chat')
def chat(request: schemas.chatrequest):
    reply = get_bot_response(request.message)
    return {'reply':reply}