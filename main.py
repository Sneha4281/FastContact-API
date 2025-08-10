from fastapi import FastAPI
import uvicorn
from service import contact_service
app=FastAPI()

app.include_router(contact_service.router,tags=["contacts"])


if __name__=="__main__":
    uvicorn.run("main:app",host="localhost",port=8000)