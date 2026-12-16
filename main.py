from fastapi import FastAPI

# #uvicorn main:app --reload - запуск, не забудь, скакать по портам через --port
app = FastAPI(title="Казино 3 топора поднял бабла")

@app.get("/")
def root():
    return "Root"

# public

@app.post("/api/v1/public/register", summary="Register", tags=["public"])
def register():
    return "register"

@app.get("/api/v1/public/instrument", summary="List Instrument", tags=["public"])
def instrument():
    return "instrument"

@app.get("/api/v1/public/orderbook/{ticker}", summary="Get Orderbook", tags=["public"])
def orderticket():
    return "orderbook/{ticker}"

@app.get("/api/v1/public/transaction/{ticker}", summary="Get transaction History", tags=["public"])
def transactionticker():
    return "transaction/{ticker}"

# balance

@app.get("/api/v1/balance/", summary="Get balance", tags=["balance"])
def balance():
    return "balance"

@app.post("/api/v1/balance/deposit", summary="Вeposit", tags=["balance"])
def deposit():
    return "deposit"

@app.post("/api/v1/balance/withdraw", summary="Withdraw", tags=["balance"])
def withdraw():
    return "withdraw"

# order

@app.post("/api/v1/order", summary="Create Order", tags=["order"])
def order():
    return "order"

@app.get("/api/v1/order", summary="List Order", tags=["order"])
def orderlist():
    return "orderlist"

@app.get("/api/v1/order/{order_id}", summary="Get order", tags=["order"])
def orderid():
    return "order/{order_id}"

@app.delete("/api/v1/order", summary="Cansel Order", tags=["order"])
def delorder():
    return "delorder"

# admin

@app.delete("/api/v1/admin/user/{user_id}", summary="Delete User", tags=["admin"])
def deluser():
    return "deluser"

@app.post("/api/v1/admin/instrument", summary="Add Instrument", tags=["admin"])
def addins():
    return "addinst"

@app.delete("/api/v1/admin/instrument/{ticker}", summary="Delete instrument", tags=["admin"])
def delinst():
    return "delinst"

@app.post("/api/v1/admin/balance/deposit", summary="Deposit", tags=["admin"])
def addodep():
    return "addodep"

@app.post("/api/v1/admin/balance/withdraw", summary="Withdraw", tags=["admin"])
def addwith():
    return "addwith"

#user

@app.delete("/api/v1/admin/{user_id}", summary="Delete User", tags=["user"])
def bannland():
    return "bannland"