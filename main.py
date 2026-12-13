from fastapi import FastAPI, Path, Query
from pydantic import BaseModel

# Create FastAPI application
app = FastAPI(
    title="My First FastAPI Application",
    description="A beginner-friendly API built as part of the Social Eagle CAIE program.",
    version="1.0.0"
)


# Standard response structure
class MessageResponse(BaseModel):
    message: str
    status: str


# 1. Root endpoint
@app.get("/", response_model=MessageResponse)
def home():
    return {
        "message": "Welcome to my FastAPI application!",
        "status": "success"
    }


# 2. Path parameter endpoint
@app.get("/greet/{name}", response_model=MessageResponse)
def greet_user(
    name: str = Path(
        ...,
        min_length=2,
        max_length=50,
        description="Enter the user's name"
    )
):
    return {
        "message": f"Hello, {name}! Welcome to FastAPI.",
        "status": "success"
    }


# 3. Query parameter endpoint
@app.get("/greet", response_model=MessageResponse)
def greet_with_query(
    name: str = Query(
        ...,
        min_length=2,
        max_length=50,
        description="Enter your name"
    )
):
    return {
        "message": f"Hello, {name}! You used a query parameter.",
        "status": "success"
    }


# 4. Health check endpoint
@app.get("/health", response_model=MessageResponse)
def health_check():
    return {
        "message": "Application is running properly.",
        "status": "healthy"
    }