from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

# Configurar carpetas
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# --- LOGIN ---
@app.get("/", response_class=HTMLResponse)
def mostrar_login(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.post("/login")
def login(correo: str = Form(...), contraseña: str = Form(...)):
    if correo == "usuario@correo.com" and contraseña == "12345":
        return RedirectResponse("/supermercado", status_code=303)
    return RedirectResponse("/", status_code=303)

# --- REGISTRO ---
@app.get("/registro", response_class=HTMLResponse)
def mostrar_registro(request: Request):
    return templates.TemplateResponse("registro.html", {"request": request})

@app.post("/registro")
def registro(nombre: str = Form(...), correo: str = Form(...), contraseña: str = Form(...), confirmar: str = Form(...)):
    if contraseña != confirmar:
        return {"error": "Las contraseñas no coinciden"}
    # Aquí en el futuro puedes guardar los datos en BD
    return RedirectResponse("/", status_code=303)

# --- SUPERMERCADO ---
@app.get("/supermercado", response_class=HTMLResponse)
def supermercado(request: Request):
    productos = [
    {"nombre": "Manzanas", "precio": "3.500", "imagen": "static\image\manzana.jpeg"},
    {"nombre": "Plátanos", "precio": "2.800", "imagen": "static\image\platanos.jpg"},
    {"nombre": "Leche", "precio": "4.200", "imagen": "static\image\leche.jpg"},
    {"nombre": "Pan integral", "precio": "5.000", "imagen": "static\image\pan_integral.avif"},
    {"nombre": "Huevos (12u)", "precio": "6.000", "imagen": "static\image\huevos.jpg"},
    {"nombre": "Cereal", "precio": "7.500", "imagen": "static\image\cereal.jpg"},
    {"nombre": "Yogurt", "precio": "3.900", "imagen": "static\image\yogurt.jpg"},
    {"nombre": "Jugo de naranja", "precio": "5.800", "imagen": "static\image\jugo.jpg"},
    {"nombre": "Queso", "precio": "8.000", "imagen": "static\image\queso.jpg"},
]
    return templates.TemplateResponse("productos.html", {"request": request, "productos": productos})
