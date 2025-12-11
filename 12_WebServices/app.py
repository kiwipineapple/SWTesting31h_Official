# pip install fastapi uvicorn
# uvicorn app:app --reload

# .../docs
# .../redoc

from fastapi import FastAPI 


app = FastAPI() 


users = [
    {"fn": "Thomas", "ln":"meier"},
    {"fn": "Ingo", "ln":"meier"},
    {"fn": "Sara", "ln":"meier"},
]


@app.get("/")
def root():
    return {"msg": "Welcome Mohamed"}



@app.get("/banana")
def banana():
    return {"msg": "Welcome Banana"} 



@app.get("/users")
def get_all_users():
    return {"users": users, "count": len(users)}


@app.get("/product/{product_id}")
def product_by_id(product_id:int) ->dict:
    """Get Product information by ID

    Args:
        product_id (int): PK Product ID

    Returns:
        dict: Product information
    """

    product_title = "Handy"
    product_id_new = product_id + 10   # als DEMO 

    return {"product": product_title, "product_id_new": product_id_new}


