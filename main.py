from fastapi import FastAPI
from app import users, kyc
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="User Signup & KYC API",
    description="API for user signup, login, and KYC document upload",
    version="1.0.0"
)

app.include_router(users.router)
app.include_router(kyc.router)
