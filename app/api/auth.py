from fastapi import APIRouter

auth_router = APIRouter()

@auth_router.post("/register")
def register():
    return {"message": "Register"}


@auth_router.post("/login")
def login():
    return {"message": "Login"}


@auth_router.post("/logout")
def logout():
    return {"message": "Logout"}
