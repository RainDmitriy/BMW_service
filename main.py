from fastapi import FastAPI
from api.auth import router as auth_router
from api.reports import router as report_router
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI(title="BMW Service API — ЛР4")

app.include_router(report_router)
app.include_router(auth_router)

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/index.html")
def index_page():
    return FileResponse("static/index.html")

@app.get("/auth.html")
def auth_page():
    return FileResponse("static/auth.html")

@app.get("/register.html")
def register_page():
    return FileResponse("static/register.html")

@app.get("/")
def redirect_to_register():
    return RedirectResponse("/register.html")
