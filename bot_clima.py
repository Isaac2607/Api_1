# =============================
# BOT DE DISCORD: CLIMA Y VOZ
# =============================

# Importar librerías necesarias
import discord                # Librería principal para interactuar con la API de Discord
from discord.ext import commands  # Módulo que facilita la creación de comandos
import requests               # Librería para realizar peticiones HTTP (para obtener el clima)
import pyttsx3                # Librería para convertir texto a voz (Text-to-Speech)
import asyncio


# =============================
# CONFIGURACIÓN DEL MOTOR DE VOZ
# =============================

# Inicializar el motor de voz


# =============================
# CONFIGURACIÓN DE INTENTS Y BOT
# =============================

# Los intents permiten al bot "escuchar" ciertos eventos de Discord.
# Aquí activamos message_content para que pueda leer el contenido de los mensajes.
intents = discord.Intents.default()
intents.message_content = True

# Crear una instancia del bot con el prefijo de comando "!"
bot = commands.Bot(command_prefix='!', intents=intents)

# =============================
# FUNCIÓN: OBTENER CLIMA
# =============================

def get_weather(city: str) -> str:
    """
    Obtiene información detallada del clima desde wttr.in (en formato JSON).
    Devuelve una cadena con el estado, temperatura, sensación térmica, humedad y viento.
    """
    url = f"https://wttr.in/{city}?format=j1"  # Formato JSON
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        # Extraer datos del JSON
        current = data["current_condition"][0]
        condition = current["weatherDesc"][0]["value"]
        temperature = current["temp_C"]
        feels_like = current["FeelsLikeC"]
        humidity = current["humidity"]
        wind_speed = current["windspeedKmph"]

        # Crear texto descriptivo
        weather_text = (
            f"{condition}  {temperature}°C "
            f"(Sensación: {feels_like}°C) "
            f" Humidity: {humidity}%  Wind speed: {wind_speed} km/h"
        )
        return weather_text

    else:
        return "No se pudo obtener la información del clima."

# =============================
# FUNCIÓN: SINTETIZAR VOZ
# =============================

import concurrent.futures

executor = concurrent.futures.ThreadPoolExecutor(max_workers=1)

def speak_blocking(text: str):
    import pyttsx3
    engine = pyttsx3.init()
    engine.setProperty('rate', 120)
    voices = engine.getProperty('voices')
    if voices:
        engine.setProperty('voice', voices[0].id)
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    del engine
# =============================
# COMANDO DEL BOT: !weather
# =============================

@bot.command()
async def weather(ctx, *, city: str):
    weather_info = get_weather(city)
    await ctx.send(f"Clima en {city}: {weather_info}")
    print("Speaking now...")

    loop = asyncio.get_event_loop()
    await loop.run_in_executor(executor, speak_blocking, weather_info)

    print("Done speaking.")

# =============================
# EJECUCIÓN DEL BOT
# =============================

# Reemplaza "TUTOKEN" con el token real de tu bot de Discord.
bot.run("bot token")