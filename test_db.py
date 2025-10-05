# from app.database import SessionLocal
# from app.models import User

# db = SessionLocal()
# users = db.query(User).all()
# print(users)

@app.get("/test-db")
def test_db(db: Session = Depends(get_db)):
    try:
        users = db.query(models.User).all()
        return {"status": "ok", "users_count": len(users)}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
