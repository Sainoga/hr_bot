from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes.resume_routes import router as resume_router
import uvicorn
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title='Resume Skills API', version='1.0.0')

#CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

#Рег routes
app.include_router(resume_router,prefix='/api/v1')

@app.get('/')
async def root():
    return {'message': 'Resume Skills API работает!'}