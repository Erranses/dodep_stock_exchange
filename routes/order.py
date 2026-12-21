from fastapi import FastAPI, APIRouter

orderapi = APIRouter(prefix="/order",
                     tags=["order"])

@orderapi.get(path="")
async def orderget():
    return "orderget"

@orderapi.post(path="")
async def orderpost():
    return "orderget"

@orderapi.delete(path="")
async def orderdelete():
    return "orderget"

@orderapi.get(path="/{order_id}")
async def order_id():
    return "orderid"
