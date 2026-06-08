from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.api import map_router, regions_router, stats_router, moscow_router
from app.core.database import engine, Base
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("📊 Создаем таблицы базы данных...")
    Base.metadata.create_all(bind=engine)
    print("✅ Таблицы созданы!")
    yield

app = FastAPI(
    title="ДТП Аналитика API",
    lifespan=lifespan
)

# 1. CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. Подключаем ВСЕ роутеры (включая Москву!)
app.include_router(map_router.router, prefix="/api")
app.include_router(regions_router.router, prefix="/api")
app.include_router(stats_router.router, prefix="/api")
app.include_router(moscow_router.router, prefix="/api")  # ← Москва подключена

# 3. Раздача статических файлов (CSS, JS, картинки)
app.mount("/static", StaticFiles(directory="static"), name="static")

# 4. Главная страница API
@app.get("/")
async def root():
    return {"message": "API работает", "docs": "/docs"}

# 5. Веб-интерфейс приложения
@app.get("/app")
async def app_root():
    return FileResponse("static/index.html")