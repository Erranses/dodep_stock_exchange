from fastapi import FastAPI, APIRouter
from routes import public, order, admin

# #uvicorn main:app --reload - запуск, не забудь, скакать по портам через --port --timeout-graceful-shutdown 10 что бы завершать через 10 секунд афкшенья
app = FastAPI(title="Казино 3 топора поднял бабла")
# public

appver = APIRouter(prefix="/api/v1")

appver.include_router(public.pubapi)

appver.include_router(order.orderapi)

appver.include_router(admin.adminapi)

app.include_router(appver)
