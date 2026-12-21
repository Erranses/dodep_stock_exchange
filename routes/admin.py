from fastapi import FastAPI, APIRouter

adminapi = APIRouter(prefix="/admin",
                     tags=["admin"])

@adminapi.delete(path="/user/{user_id}")
async def userdel():
    return "userdel"

@adminapi.post(path="/instrument")
async def instrument():
    return "instrument"

@adminapi.delete(path="/instrument/{ticker}")
async def delinst():
    return "delinst"

@adminapi.post(path="/balance/deposit")
async def deposit():
    return "deposit"

@adminapi.post(path="/balance/withdraw")
async def withdraw():
    return "withdraw"

@adminapi.delete(path="/{user_id}")
async def deluser():
    return "deluser"
