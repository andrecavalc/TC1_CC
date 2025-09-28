from fastapi import FastAPI, Request

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello World"}

@app.get("/auth/me")
def read_auth_me():
    return {"status": "Hello World"}

@app.post("/auth/me")
async def auth_me(request: Request):
    user = request.headers.get("user", "desconhecido")
    return {"user": user, "ping": "pong"}
