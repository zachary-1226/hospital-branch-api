from fastapi import FastAPI
from app.Api.routers import hospital_router, branch_router
from app.Infrastructure.db.models import Base
from app.Infrastructure.db.session import engine

app = FastAPI(title="Hospital API - Multi-Branch Clean Architecture")

# Create tables
Base.metadata.create_all(bind=engine)

# Routers
app.include_router(hospital_router.router)
app.include_router(branch_router.router)

print("Zachary 的本地服务已启动，一切正常...", flush=True)

@app.on_event("startup")
async def startup_event():
    print("Zachary 的本地服务已启动，一切正常...", flush=True)
