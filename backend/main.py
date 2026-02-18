from fastapi import FastAPI
from pydantic import BaseModel 

app = FastAPI()

#Estado  memoria
user_states = {}

class Message(BaseModel):
    user_id: str
    text: str

@app.post("/message")
def receive_message(message: Message):
    user_id = message.user_id
    text = message.text.strip()

    # Si es la primera vez que escribe
    if user_id not in user_states:
        user_states[user_id] = {"step": "menu"}

    current_step = user_states[user_id]["step"]

    # Paso menú principal
    if current_step == "menu":
        if text == "1":
            return {
                "reply": "💆‍♀️ Nuestros precios:\n- Depilación láser: $8000\n- Limpieza facial: $6000\n- Lifting pestañas: $7000\n\nEscribí cualquier cosa para volver al menú."
            }

        elif text == "2":
            user_states[user_id]["step"] = "ask_name"
            return {"reply": "Perfecto 🙌 ¿Cuál es tu nombre?"}

        elif text == "3":
            return {
                "reply": "🔥 Promo del mes: 20% off en limpieza facial.\n\nEscribí cualquier cosa para volver al menú."
            }

        elif text == "4":
            return {"reply": "En breve una persona te va a responder 👩‍💻"}

        else:
            return {
                "reply": "Hola 👋 Gracias por escribir a Glow Estética.\n\n1️⃣ Consultar precios\n2️⃣ Sacar turno\n3️⃣ Promociones\n4️⃣ Hablar con una persona"
            }

    # Paso pedir nombre
    elif current_step == "ask_name":
        user_states[user_id]["name"] = text
        user_states[user_id]["step"] = "ask_service"
        return {"reply": "¿Qué servicio querés?\n- Depilación láser\n- Limpieza facial\n- Lifting pestañas"}

    # Paso pedir servicio
    elif current_step == "ask_service":
        user_states[user_id]["service"] = text
        user_states[user_id]["step"] = "ask_date"
        return {"reply": "¿Qué día preferís?"}

    # Paso pedir fecha
    elif current_step == "ask_date":
        name = user_states[user_id]["name"]
        service = user_states[user_id]["service"]
        date = text

        user_states[user_id]["step"] = "menu"

        return {
            "reply": f"Gracias {name} 🙌\nRecibimos tu solicitud para {service} el día {date}.\nEn breve confirmamos disponibilidad."
        }

    return {"reply": "Error en el sistema."}