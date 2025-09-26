# main.py
from fastapi import FastAPI
from pydantic import BaseModel
import re
from typing import Dict

app = FastAPI(title="Chatbot Operaciones Básicas")

# --------- Esquemas ----------
class MathRequest(BaseModel):
    pregunta: str      # ejemplo: "Cuánto es 5 + 5"
    respuesta: str     # ejemplo: "10"

class ChatbotResponse(BaseModel):
    expresion: str
    respuesta_usuario: str
    es_correcta: bool
    resultado_correcto: str
    mensaje: str

# --------- Funciones ----------
def resolver_operacion(pregunta: str) -> str:
    """
    Extrae números y operación (+ - * /) de la pregunta
    y devuelve el resultado como string.
    """
    # Buscar números (pueden ser negativos) y operador
    match = re.findall(r"(-?\d+|\+|\-|\*|/)", pregunta)

    if len(match) < 3:
        raise ValueError("No se pudo interpretar la operación.")

    num1 = int(match[0])
    operador = match[1]
    num2 = int(match[2])

    if operador == "+":
        return str(num1 + num2)
    elif operador == "-":
        return str(num1 - num2)
    elif operador == "*":
        return str(num1 * num2)
    elif operador == "/":
        if num2 == 0:
            return "Error: división entre 0"
        return str(num1 / num2)
    else:
        raise ValueError("Operación no soportada.")

# --------- Endpoint principal ----------
@app.post("/resolver/", response_model=ChatbotResponse)
def resolver_pregunta(req: MathRequest):
    try:
        resultado_correcto = resolver_operacion(req.pregunta)
        
        es_correcta = req.respuesta == resultado_correcto
        mensaje = "✅ Correcto!" if es_correcta else f"❌ Incorrecto. El resultado correcto es {resultado_correcto}"

        return {
            "expresion": req.pregunta,
            "respuesta_usuario": req.respuesta,
            "es_correcta": es_correcta,
            "resultado_correcto": resultado_correcto,
            "mensaje": mensaje
        }
    except Exception as e:
        return {
            "expresion": req.pregunta,
            "respuesta_usuario": req.respuesta,
            "es_correcta": False,
            "resultado_correcto": "",
            "mensaje": f"Error: {str(e)}"
        }
