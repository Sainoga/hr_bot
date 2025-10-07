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

@app.get('/health')
async def health_check():
    return {'status': 'ok'}

if __name__ == '__main__':
    uvicorn.run(
        "api.main:app",
        host=os.getenv('HOST', '0.0.0.0'),
        port=int(os.getenv('API_PORT', '8000')),
        reload=True
    )