from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware  # Для dev, в проде отключить
from routers import auth, users, products, reports

app = FastAPI(title="Onion Bookkeeping", docs_url=None, redoc_url=None) \


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/auth")
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(products.router, prefix="/products", tags=["products"])
app.include_router(reports.router, prefix="/reports", tags=["reports"])

# Запуск: uvicorn main:app --host 127.0.0.1 --port 8000 --no-access-log