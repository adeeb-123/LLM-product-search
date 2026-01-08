from fastapi import FastAPI
from app.api.health import router as health_router
from app.api.products import router as product_router
from app.api.search import router as search_router
from app.embeddings.vector_store import connect_milvus
from app.api.recommend import router as recommend_router
from app.api.chat import router as chat_router

app = FastAPI(
    title="LLM Product Search",
    version="1.0.0"
)

@app.on_event("startup")
async def startup_event():
    connect_milvus()

app.include_router(health_router)
app.include_router(product_router)
app.include_router(search_router)
app.include_router(recommend_router)
app.include_router(chat_router)

@app.get("/")
def root():
    return {
        "status": "ok",
        "service": "LLM Product Search API"
    }
