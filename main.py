from fastapi import FastAPI, HTTPException, Body,APIRouter
from pydantic import BaseModel, Field, model_validator,EmailStr
import sqlite3
import asyncio
class UserCreate(BaseModel):
    email: EmailStr
    password: str


from pwdlib import PasswordHash
import sqlite3

@app.post("/user")
async def create_user(user: UserCreate):
    await asyncio.sleep(1)
    return {
        "email": user.email,
        "password":user.password }
@app.get("/login")
async def login_user(user: UserCreate):
    if user.password ==: