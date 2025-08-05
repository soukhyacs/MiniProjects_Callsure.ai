from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from starlette.responses import RedirectResponse

app = FastAPI()

# Allow templates to be rendered
templates = Jinja2Templates(directory="templates")

# Store users in a dictionary (mock database)
users = {
    "admin": "admin123"
}

# Allow CORS if needed (optional)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", response_class=HTMLResponse)
def root():
    return RedirectResponse(url="/login")

@app.get("/login", response_class=HTMLResponse)
def login_form(request: Request):
    return templates.TemplateResponse("login.html", {"request": request, "message": ""})

@app.post("/login", response_class=HTMLResponse)
def login(request: Request, username: str = Form(...), password: str = Form(...)):
    if username in users and users[username] == password:
        return templates.TemplateResponse("login.html", {"request": request, "message": "Login Successful ✅"})
    return templates.TemplateResponse("login.html", {"request": request, "message": "❌ Wrong username or password"})

@app.get("/register", response_class=HTMLResponse)
def register_form(request: Request):
    return templates.TemplateResponse("register.html", {"request": request, "message": ""})

@app.post("/register", response_class=HTMLResponse)
def register(request: Request, username: str = Form(...), password: str = Form(...)):
    if username in users:
        return templates.TemplateResponse("register.html", {"request": request, "message": "❌ Username already exists!"})
    users[username] = password
    return templates.TemplateResponse("register.html", {"request": request, "message": "✅ Registration Successful!"})
