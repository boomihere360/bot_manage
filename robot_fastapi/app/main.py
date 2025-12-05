from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import robots, auth
from app.db.session import init_db


app = FastAPI(title="Robot Management API - LUKK Automation Solutions")


app.add_middleware(
CORSMiddleware,
allow_origins=["*"],
allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"],
)


app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(robots.router, prefix="/robots", tags=["robots"])


@app.on_event("startup")
async def startup_event():
init_db()