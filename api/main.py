from fastapi import FastAPI
from api.routes import books, recommendations, benchmarks

app = FastAPI(title="Grind · Demo")
for module in (books, recommendations, benchmarks):
    app.include_router(module.router, prefix="/api/v1")
