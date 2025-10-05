from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import auth, tickets, comments
from app.database import get_db
from app import models 
from fastapi import Depends
from sqlalchemy.orm import Session  

app = FastAPI()

# Allow frontend origin
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,           # List of allowed origins
    allow_credentials=True,
    allow_methods=["*"],             # GET, POST, PUT, DELETE, etc.
    allow_headers=["*"],             # Any headers
)

# Include routers
app.include_router(auth.router, prefix="/auth") 
app.include_router(tickets.router, prefix="/tickets", tags=["tickets"])
app.include_router(comments.router, prefix="/tickets", tags=["comments"])

# 3️⃣ Define your routes
@app.get("/")
def root():
    return {"message": "Backend is running ✅"}

@app.get("/api/test")
def test():
    return {"status": "ok"}

@app.get("/test-db")
def test_db(db: Session = Depends(get_db)):
    try:
        users = db.query(models.User).all()
        return {"status": "ok", "users_count": len(users)}
    except Exception as e:
        return {"status": "error", "detail": str(e)}

# FastAPI CORS check endpoint
@app.get("/test-cors")
def test_cors():
    return {"msg": "CORS OK"}
