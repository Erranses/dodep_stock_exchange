from fastapi import FastAPI, APIRouter

pubapi = APIRouter(prefix="/public",
                   tags=["public"])

@pubapi.post(path="/register")
async def register():
    return "register"

@pubapi.get(path="/instrument")
async def instrument():
    return "instrument"

@pubapi.get(path="/orderbook/{ticker}")
async def orderbook():
    return "orderbook"

@pubapi.get(path="/transaction/{ticker}")
async def transaction():
    return "transaction"
