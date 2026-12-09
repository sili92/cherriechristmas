import os
import telebot
import sqlite3
import random
import time
import threading
import html
from datetime import datetime, timezone, timedelta

# ==========================================
# CONFIGURACIÓN PRINCIPAL
# ==========================================
BOT_TOKEN = os.environ["BOT_TOKEN"]
ADMINS = {int(x.strip()) for x in os.environ["ADMINS"].split(",") if x.strip()}  # IDs de @kirschteiinz y @zilbato

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")

# ==========================================
# DEFINICIÓN DE PROMOCIONES Y PROBABILIDADES
# ==========================================
PROMOS = {
    1: {
        "nombre_corto": "𝖫𝗅é𝗏𝖺𝗍𝖾 𝖾𝗅 𝖽𝗈𝖻𝗅𝖾 𝖽𝖾 𝖽í𝖺𝗌 𝗉𝗈𝗋 𝖾𝗅 𝗉𝗋𝖾𝖼𝗂𝗈 𝗈𝗋𝗂𝗀𝗂𝗇𝖺𝗅.",
        "prefijo": "DOUBLERRIE",
        "peso": 15,
        "plantilla": (
            "ㅤㅤㅤ˗ˋ   𐔌   ︵ ♡   ¡𝖫𝖺 𝗌𝗎𝖾𝗋𝗍𝖾 𝗁𝖺 𝖽𝖾𝖼𝗂𝖽𝗂𝖽𝗈 𝗉𝗈𝗋 𝗍í! \n"
            "ㅤㅤㅤㅤㅤㅤㅤㅤㅤ  𝗍𝗎 𝗉𝗅𝖺𝗇 𝖺𝗌𝗂𝗀𝗇𝖺𝖽𝗈 𝖾𝗌: \n"
            "ㅤㅤ๑ㅤ𝖫𝗅é𝗏𝖺𝗍𝖾 𝖾𝗅 𝖽𝗈𝖻𝗅𝖾 𝖽𝖾 𝖽í𝖺𝗌 𝗉𝗈𝗋 𝖾𝗅 𝗉𝗋𝖾𝖼𝗂𝗈 𝗈𝗋𝗂𝗀𝗂𝗇𝖺𝗅. \n\n"
            "⎯     ¿𝖤𝗇 𝗊𝗎é 𝖼𝗈𝗇𝗌𝗂𝗌𝗍𝖾? 𝖥á𝖼𝗂𝗅, 𝗇𝗎𝖾𝗌𝗍𝗋𝖺 𝖺𝖽𝗆𝗂𝗇 𝗍𝖾 𝖿𝖺𝖼𝗂𝗅𝗂𝗍𝖺𝗋á 𝗅𝖺 𝗅𝗂𝗌𝗍𝖺 𝖽𝖾 𝗉𝗋𝖾𝖼𝗂𝗈𝗌 𝖼𝗈𝗇 𝗅𝗈𝗌 𝗊𝗎𝖾 𝖼𝗈𝗇𝗍𝖺𝗆𝗈𝗌, 𝗒 𝖼𝗈𝗇 𝖼𝗎𝖺𝗅𝗊𝗎𝗂𝖾𝗋 𝗉𝗅𝖺𝗇 𝗊𝗎𝖾 𝖾𝗅𝗂𝗃𝖺𝗌, 𝗍𝗎 𝖾𝗌𝗍𝖺𝖽í𝖺 𝖾𝗇 𝖾𝗅 𝗉𝗋𝗂𝗏 𝖽𝗎𝗋𝖺𝗋á 𝖾𝗅 𝖽𝗈𝖻𝗅𝖾, 𝖼𝗈𝗇 𝖾𝗅 𝗆𝗂𝗌𝗆𝗈 𝗉𝗋𝖾𝖼𝗂𝗈 𝖽𝖾𝗅 𝗉𝗅𝖺𝗇.\n"
            "⎯     𝖤𝗃𝖾𝗆𝗉𝗅𝗈: ¿𝖰𝗎𝗂𝖾𝗋𝖾𝗌 𝖼𝗈𝗆𝗉𝗋𝖺𝗋 15 𝖽í𝖺𝗌? 𝖳𝖾 𝗊𝗎𝖾𝖽𝖺𝗋á𝗌 30 𝖽í𝖺𝗌, 𝗉𝖺𝗀𝖺𝗇𝖽𝗈 ú𝗇𝗂𝖼𝖺𝗆𝖾𝗇𝗍𝖾 𝖾𝗅 𝖼𝗈𝗌𝗍𝗈 𝖽𝖾𝗅 𝗉𝗅𝖺𝗇 𝖽𝖾 15 𝖽í𝖺𝗌.\n\n"
            "꒰ᐢ. .ᐢ꒱  𝖯𝖺𝗋𝖺 𝖺𝖼𝗍𝗂𝗏𝖺𝗋 𝗍𝗎 𝗌𝗎𝗌𝖼𝗋𝗂𝗉𝖼𝗂ó𝗇, 𝗎𝗌𝖺 <code>/redeem {code}</code>"
        )
    },
    2: {
        "nombre_corto": "𝖯𝖺𝗀𝖺 𝗍𝗎 𝖼𝗎𝗉𝗈 𝖾 𝗂𝗇𝗏𝗂𝗍𝖺 𝖺 𝗎𝗇 𝖺𝗆𝗂𝗀𝗈.",
        "prefijo": "TWINWITCH",
        "peso": 30,
        "plantilla": (
            "ㅤㅤㅤ˗ˋ   𐔌   ︵ ♡   ¡𝖫𝖺 𝗌𝗎𝖾𝗋𝗍𝖾 𝗁𝖺 𝖽𝖾𝖼𝗂𝖽𝗂𝖽𝗈 𝗉𝗈𝗋 𝗍í! \n"
            "ㅤㅤㅤㅤㅤㅤㅤㅤㅤ  𝗍𝗎 𝗉𝗅𝖺𝗇 𝖺𝗌𝗂𝗀𝗇𝖺𝖽𝗈 𝖾𝗌: \n"
            "ㅤㅤㅤㅤ  ๑ㅤ𝖯𝖺𝗀𝖺 𝗍𝗎 𝖼𝗎𝗉𝗈 𝖾 𝗂𝗇𝗏𝗂𝗍𝖺 𝖺 𝗎𝗇 𝖺𝗆𝗂𝗀𝗈. \n\n"
            ". 𝜗ৎ    𝖳𝖺𝗅 𝖼𝗈𝗆𝗈 𝖾𝗅 𝗇𝗈𝗆𝖻𝗋𝖾 𝗅𝗈 𝖽𝗂𝖼𝖾, 𝗉𝗎𝖾𝖽𝖾𝗌 𝗂𝗇𝗏𝗂𝗍𝖺𝗋 𝖺 𝗎𝗇 𝖺𝗆𝗂𝗀𝗈 𝖺 𝖽𝗂𝗌𝖿𝗋𝗎𝗍𝖺𝗋 𝖽𝖾𝗅 𝗉𝗋𝗂𝗏, 𝗌𝗂𝗇 𝗊𝗎𝖾 𝗌𝖾 𝗍𝖾 𝖺𝗉𝗅𝗂𝗊𝗎𝖾𝗇 𝖼𝗈𝗌𝗍𝗈𝗌 𝖾𝗑𝗍𝗋𝖺. \n"
            "¿𝖭𝗈 𝗍𝗂𝖾𝗇𝖾𝗌 𝖺 𝗊𝗎𝗂é𝗇 𝗂𝗇𝗏𝗂𝗍𝖺𝗋? ¡𝖳𝗋𝖺𝗇𝗊𝗎𝗂𝗅𝗈! 𝗍𝖾𝗇𝖾𝗆𝗈𝗌 𝗎𝗇𝖺 𝖺𝗅𝗍𝖾𝗋𝗇𝖺𝗍𝗂𝗏𝖺 𝗉𝖺𝗋𝖺 𝖾𝗌𝗍𝗈𝗌 𝖼𝖺𝗌𝗈𝗌, 𝗉𝗎𝖾𝖽𝖾𝗌 𝗎𝗌𝖺𝗋 𝗉𝖺𝗋𝖺 𝗋𝖾𝖼𝗂𝖻𝗂𝗋 𝗈𝗍𝗋𝖺 𝗈𝗉𝗈𝗋𝗍𝗎𝗇𝗂𝖽𝖺𝖽 𝖽𝖾  𝗉𝗋𝗈𝗆𝗈𝖼𝗂ó𝗇, 𝗌𝗂𝖾𝗇𝖽𝗈 𝖾𝗌𝗍𝖾 𝗍𝗎 ú𝗅𝗍𝗂𝗆𝗈 𝗂𝗇𝗍𝖾𝗇𝗍𝗈.\n\n"
            "꒰ᐢ. .ᐢ꒱  𝖯𝖺𝗋𝖺 𝖺𝖼𝗍𝗂𝗏𝖺𝗋 𝗍𝗎 𝗌𝗎𝗌𝖼𝗋𝗂𝗉𝖼𝗂ó𝗇, 𝗎𝗌𝖺 <code>/redeem {code}</code>\n"
            " ೄ ㅤ 𝖤𝗇 𝖼𝖺𝗌𝗈 𝖽𝖾 𝗊𝗎𝖾𝗋𝖾𝗋 𝖼𝖺𝗆𝖻𝗂𝖺𝗋 𝖾𝗌𝗍𝖾 𝗉𝗅𝖺𝗇, 𝗎𝗌𝖺 /luckier"
        )
    },
    3: {
        "nombre_corto": "30% 𝖽𝖾 𝖽𝖾𝗌𝖼𝗎𝖾𝗇𝗍𝗈 𝖾𝗇 𝖼𝗎𝖺𝗅𝗊𝗎𝗂𝖾𝗋 𝗉𝗅𝖺𝗇.",
        "prefijo": "THIRTYCHERRIES",
        "peso": 30,
        "plantilla": (
            "ㅤㅤㅤ˗ˋ   𐔌   ︵ ♡   ¡𝖫𝖺 𝗌𝗎𝖾𝗋𝗍𝖾 𝗁𝖺 𝖽𝖾𝖼𝗂𝖽𝗂𝖽𝗈 𝗉𝗈𝗋 𝗍í! \n"
            "ㅤㅤㅤㅤㅤㅤㅤㅤㅤ  𝗍𝗎 𝗉𝗅𝖺𝗇 𝖺𝗌𝗂𝗀𝗇𝖺𝖽𝗈 𝖾𝗌: \n"
            "ㅤㅤㅤㅤ  ๑ㅤ30% 𝖽𝖾 𝖽𝖾𝗌𝖼𝗎𝖾𝗇𝗍𝗈 𝖾𝗇 𝖼𝗎𝖺𝗅𝗊𝗎𝗂𝖾𝗋 𝗉𝗅𝖺𝗇.\n\n"
            "    ꒰  𔗨۪ 𝆬   .   𝖢𝗈𝗇 𝖾𝗌𝗍𝖺 𝗉𝗋𝗈𝗆𝗈𝖼𝗂ó𝗇 𝗈𝖻𝗍𝗂𝖾𝗇𝖾𝗌 𝗎𝗇𝖺 𝗂𝗇𝖼𝗋𝖾í𝖻𝗅𝖾 𝗋𝖾𝖻𝖺𝗃𝖺 𝖽𝖾𝗅 30% 𝖾𝗇 𝗍𝗈𝖽𝗈𝗌 𝗅𝗈𝗌 𝗉𝗅𝖺𝗇𝖾𝗌 𝗊𝗎𝖾 𝗉𝗋𝖾𝗌𝖾𝗇𝗍𝖺𝗆𝗈𝗌. 𝖼𝗎𝖺𝗅𝗊𝗎𝗂𝖾𝗋 𝗉𝗅𝖺𝗇 𝗌𝖾 𝗏𝗎𝖾𝗅𝗏𝖾 𝖺ú𝗇 𝗆á𝗌 𝖺𝗌𝖾𝗊𝗎𝗂𝖻𝗅𝖾.\n\n"
            "꒰ᐢ. .ᐢ꒱  𝖯𝖺𝗋𝖺 𝖺𝖼𝗍𝗂𝗏𝖺𝗋 𝗍𝗎 𝗌𝗎𝗌𝖼𝗋𝗂𝗉𝖼𝗂ó𝗇, 𝗎𝗌𝖺 <code>/redeem {code}</code>"
        )
    },
    4: {
        "nombre_corto": "50% 𝖽𝖾 𝖽𝖾𝗌𝖼𝗎𝖾𝗇𝗍𝗈 𝖾𝗇 𝖼𝗎𝖺𝗅𝗊𝗎𝗂𝖾𝗋 𝗉𝗅𝖺𝗇.",
        "prefijo": "FIFTYFIFTY",
        "peso": 15,
        "plantilla": (
            "ㅤㅤㅤ˗ˋ   𐔌   ︵ ♡   ¡𝖫𝖺 𝗌𝗎𝖾𝗋𝗍𝖾 𝗁𝖺 𝖽𝖾𝖼𝗂𝖽𝗂𝖽𝗈 𝗉𝗈𝗋 𝗍í! \n"
            "ㅤㅤㅤㅤㅤㅤㅤㅤㅤ  𝗍𝗎 𝗉𝗅𝖺𝗇 𝖺𝗌𝗂𝗀𝗇𝖺𝖽𝗈 𝖾𝗌: \n"
            "ㅤㅤㅤㅤ  ๑ㅤ50% 𝖽𝖾 𝖽𝖾𝗌𝖼𝗎𝖾𝗇𝗍𝗈 𝖾𝗇 𝖼𝗎𝖺𝗅𝗊𝗎𝗂𝖾𝗋 𝗉𝗅𝖺𝗇.\n\n"
            ".°   ୭ ¡𝖬𝖺𝗋𝖺𝗏𝗂𝗅𝗅𝗈𝗌𝗈! 𝖠𝗁𝗈𝗋𝖺 𝗉𝗎𝖾𝖽𝖾𝗌 𝖺𝖽𝗊𝗎𝗂𝗋𝗂𝗋 𝖼𝗎𝖺𝗅𝗊𝗎𝗂𝖾𝗋𝖺 𝖽𝖾 𝗇𝗎𝖾𝗌𝗍𝗋𝗈𝗌 𝗉𝗅𝖺𝗇𝖾𝗌, 𝗉𝖺𝗀𝖺𝗇𝖽𝗈 𝗍𝖺𝗇 𝗌𝗈𝗅𝗈 𝗅𝖺 𝗆𝗂𝗍𝖺𝖽 𝖽𝖾 𝗌𝗎 𝗉𝗋𝖾𝖼𝗂𝗈 𝗈𝗋𝗂𝗀𝗂𝗇𝖺𝗅, 𝗇𝗂 𝗆á𝗌 𝗇𝗂 𝗆𝖾𝗇𝗈𝗌.\n\n"
            "꒰ᐢ. .ᐢ꒱  𝖯𝖺𝗋𝖺 𝖺𝖼𝗍𝗂𝗏𝖺𝗋 𝗍𝗎 𝗌𝗎𝗌𝖼𝗋𝗂𝗉𝖼𝗂ó𝗇, 𝗎𝗌𝖺 <code>/redeem {code}</code>"
        )
    },
    5: {
        "nombre_corto": "20 𝖽í𝖺𝗌 𝗍𝗈𝗍𝖺𝗅𝗆𝖾𝗇𝗍𝖾 𝗀𝗋𝖺𝗍𝗂𝗌.",
        "prefijo": "FREEGHOST",
        "peso": 10,
        "plantilla": (
            "ㅤㅤㅤ˗ˋ   𐔌   ︵ ♡   ¡𝖫𝖺 𝗌𝗎𝖾𝗋𝗍𝖾 𝗁𝖺 𝖽𝖾𝖼𝗂𝖽𝗂𝖽𝗈 𝗉𝗈𝗋 𝗍í! \n"
            "ㅤㅤㅤㅤㅤㅤㅤㅤㅤ  𝗍𝗎 𝗉𝗅𝖺𝗇 𝖺𝗌𝗂𝗀𝗇𝖺𝖽𝗈 𝖾𝗌: \n"
            "ㅤㅤㅤㅤㅤㅤ    ๑ㅤ20 𝖽í𝖺𝗌 𝗍𝗈𝗍𝖺𝗅𝗆𝖾𝗇𝗍𝖾 𝗀𝗋𝖺𝗍𝗂𝗌.\n\n"
            "¡𝖤𝗇𝗁𝗈𝗋𝖺𝖻𝗎𝖾𝗇𝖺! 𝖳𝖾 𝗁𝖺𝗌 𝗍𝗈𝗉𝖺𝖽𝗈 𝖼𝗈𝗇 𝗅𝖺 𝗆𝖾𝗃𝗈𝗋 𝗉𝗋𝗈𝗆𝗈𝖼𝗂ó𝗇 𝗊𝗎𝖾 𝗉𝗈𝗌𝖾𝖾𝗆𝗈𝗌, 𝖽𝗈𝗇𝖽𝖾 𝗍𝖾 𝗅𝗅𝖾𝗏𝖺𝗌 𝗍𝗈𝖽𝖺 𝖾𝗌𝗍𝖺 𝖼𝖺𝗇𝗍𝗂𝖽𝖺𝖽 𝖽𝖾 𝖽í𝖺𝗌 𝖺𝖽𝗂𝖼𝗂𝗈𝗇𝖺𝗅𝖾𝗌 𝖺 𝗍𝗎 𝖼𝗈𝗆𝗉𝗋𝖺, 𝗅𝖺 𝖼𝗎𝖺𝗅 𝖽𝖾𝖻𝖾 𝗌𝖾𝗋 𝗆𝖺𝗒𝗈𝗋 𝖺 15 𝖽í𝖺𝗌.\n\n"
            "꒰ᐢ. .ᐢ꒱  𝖯𝖺𝗋𝖺 𝖺𝖼𝗍𝗂𝗏𝖺𝗋 𝗍𝗎 𝗌𝗎𝗌𝖼𝗋𝗂𝗉𝖼𝗂ó𝗇, 𝗎𝗌𝖺 <code>/redeem {code}</code>"
        )
    }
}

# ==========================================
# BASE DE DATOS SQLITE
# ==========================================
db_lock = threading.Lock()
DB_PATH = os.getenv("DB_PATH", "cherrys_bot.db")
conn = sqlite3.connect(DB_PATH, check_same_thread=False)
cursor = conn.cursor()

with db_lock:
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            user_id INTEGER PRIMARY KEY,
            username TEXT,
            first_name TEXT,
            promo_id INTEGER,
            codigo TEXT UNIQUE,
            luckier_usado INTEGER DEFAULT 0,
            canjeado INTEGER DEFAULT 0,
            compra_id TEXT UNIQUE,
            fecha_canje TEXT
        )
    """)
    conn.commit()

# ==========================================
# FUNCIONES AUXILIARES
# ==========================================
def obtener_hora_gmt4():
    tz = timezone(timedelta(hours=-4))
    ahora = datetime.now(tz)
    hora = ahora.strftime("%I:%M").lstrip("0")
    ampm = "a.m" if ahora.hour < 12 else "p.m"
    return f"{ahora.strftime('%d/%m/%Y')} {hora} {ampm} (GMT-4)"

def formatear_usuario(username, first_name):
    if username:
        return f"@{username}"
    return html.escape(first_name or "Usuario")

def actualizar_datos_user(user):
    with db_lock:
        cursor.execute("SELECT user_id FROM usuarios WHERE user_id = ?", (user.id,))
        if cursor.fetchone():
            cursor.execute(
                "UPDATE usuarios SET username = ?, first_name = ? WHERE user_id = ?",
                (user.username, user.first_name, user.id)
            )
        else:
            cursor.execute(
                "INSERT INTO usuarios (user_id, username, first_name) VALUES (?, ?, ?)",
                (user.id, user.username, user.first_name)
            )
        conn.commit()

def sortear_promo():
    ids = list(PROMOS.keys())
    pesos = [PROMOS[i]["peso"] for i in ids]
    return random.choices(ids, weights=pesos, k=1)[0]

def generar_codigo_unico(promo_id):
    prefijo = PROMOS[promo_id]["prefijo"]
    with db_lock:
        while True:
            sufijo = f"{random.randint(0, 99):02d}"
            codigo = f"{prefijo}{sufijo}"
            cursor.execute("SELECT 1 FROM usuarios WHERE codigo = ?", (codigo,))
            if not cursor.fetchone():
                return codigo

def generar_id_compra_unico():
    with db_lock:
        while True:
            compra_id = f"{random.randint(1000000, 9999999)}"
            cursor.execute("SELECT 1 FROM usuarios WHERE compra_id = ?", (compra_id,))
            if not cursor.fetchone():
                return compra_id

def proceso_ruleta(chat_id, user_id, promo_id, codigo):
    msg = bot.send_message(
        chat_id,
        "ㅤ ̗̀ ː͡₊ˀㅤ𝓑𝗎𝗌𝖼𝖺𝗇𝖽𝗈 𝗎𝗇𝖺 𝗉𝗋𝗈𝗆𝗈𝖼𝗂ó𝗇 𝗉𝖾𝗋𝖿𝖾𝖼𝗍𝖺 𝗉𝖺𝗋𝖺 𝗍í... \n"
        "ㅤㅤㅤㅤㅤ ⊹ ㅤㅤ𝖺𝗀𝗎𝖺𝗋𝖽𝖺 𝗎𝗇𝗈𝗌 𝗌𝖾𝗀𝗎𝗇𝖽𝗈𝗌."
    )
    time.sleep(10)
    texto_final = PROMOS[promo_id]["plantilla"].format(code=codigo)
    try:
        bot.edit_message_text(texto_final, chat_id, msg.message_id)
    except Exception:
        bot.send_message(chat_id, texto_final)

# ==========================================
# COMANDOS DE USUARIO
# ==========================================
@bot.message_handler(commands=["start"])
def cmd_start(message):
    user = message.from_user
    actualizar_datos_user(user)
    nombre_display = formatear_usuario(user.username, user.first_name)

    texto = (
        f"ㅤㅤㅤㅤ꒰ ♡ྀི ꒱ㅤㅤ𝓗𝖾𝗅𝗅𝗈 𝗍𝗁𝖾𝗋𝖾, {nombre_display} ! ㅤㅤㅤㅤㅤㅤㅤㅤ\n"
        "𝓢𝗈𝗒 𝖾𝗅 𝖻𝗈𝗍 𝖽𝖾 𝗌𝗎𝖻'𝗌 𝖾𝗌𝗉𝖾𝖼𝗂𝖺𝗅𝖾𝗌 𝖽𝖾 𝖼𝗁𝖾𝗋𝗋𝗒'𝗌, 𝖽𝗈𝗇𝖽𝖾 𝗉𝗎𝖾𝖽𝖾𝗌 𝖼𝗈𝗇𝗌𝖾𝗀𝗎𝗂𝗋 𝗎𝗇 𝗉𝗅𝖺𝗇 𝖾𝗑𝖼𝗅𝗎𝗌𝗂𝗏𝗈 𝖼𝗈𝗇 𝗉𝗋𝖾𝖼𝗂𝗈𝗌 𝗒 𝖻𝖾𝗇𝖾𝖿𝗂𝖼𝗂𝗈𝗌 ú𝗇𝗂𝖼𝗈𝗌.\n"
        "𝗎𝗌𝖺 /lucky 𝗉𝖺𝗋𝖺 𝗋𝖾𝖼𝗂𝖻𝗂𝗋 𝗎𝗇𝖺 𝖽𝖾 𝗇𝗎𝖾𝗌𝗍𝗋𝖺𝗌 𝗉𝗋𝗈𝗆𝗈𝖼𝗂𝗈𝗇𝖾𝗌 𝖽𝖾 𝗆𝖺𝗇𝖾𝗋𝖺 𝖺𝗅𝖾𝖺𝗍𝗈𝗋𝗂𝖺."
    )
    bot.send_message(message.chat.id, texto)

@bot.message_handler(commands=["lucky"])
def cmd_lucky(message):
    user = message.from_user
    actualizar_datos_user(user)

    with db_lock:
        cursor.execute("SELECT promo_id, codigo FROM usuarios WHERE user_id = ?", (user.id,))
        row = cursor.fetchone()

    if row and row[0] is not None:
        bot.send_message(
            message.chat.id,
            f"꒰ᐢ. .ᐢ꒱  𝖸𝖺 𝗁𝖺𝗌 𝗎𝗌𝖺𝖽𝗈 𝗍𝗎 𝗂𝗇𝗍𝖾𝗇𝗍𝗈 𝖽𝖾 /lucky.\n"
            f"𝖳𝗎 𝖼ó𝖽𝗂𝗀𝗈 𝖺𝗌𝗂𝗀𝗇𝖺𝖽𝗈 𝖾𝗌: <code>/redeem {row[1]}</code>"
        )
        return

    promo_id = sortear_promo()
    codigo = generar_codigo_unico(promo_id)

    with db_lock:
        cursor.execute(
            "UPDATE usuarios SET promo_id = ?, codigo = ? WHERE user_id = ?",
            (promo_id, codigo, user.id)
        )
        conn.commit()

    threading.Thread(
        target=proceso_ruleta,
        args=(message.chat.id, user.id, promo_id, codigo),
        daemon=True
    ).start()

@bot.message_handler(commands=["luckier"])
def cmd_luckier(message):
    user = message.from_user
    actualizar_datos_user(user)

    with db_lock:
        cursor.execute(
            "SELECT promo_id, luckier_usado, canjeado FROM usuarios WHERE user_id = ?",
            (user.id,)
        )
        row = cursor.fetchone()

    if not row or row[0] is None:
        bot.send_message(message.chat.id, "𝖯𝗋𝗂𝗆𝖾𝗋𝗈 𝖽𝖾𝖻𝖾𝗌 𝗎𝗌𝖺𝗋 /lucky 𝗉𝖺𝗋𝖺 𝗈𝖻𝗍𝖾𝗇𝖾𝗋 𝗎𝗇𝖺 𝗉𝗋𝗈𝗆𝗈𝖼𝗂ó𝗇.")
        return

    promo_actual, luckier_usado, canjeado = row

    if canjeado == 1:
        bot.send_message(message.chat.id, "𝖸𝖺 𝗁𝖺𝗌 𝖼𝖺𝗇𝗃𝖾𝖺𝖽𝗈 𝗍𝗎 𝗉𝗋𝗈𝗆𝗈𝖼𝗂ó𝗇, 𝗇𝗈 𝗉𝗎𝖾𝖽𝖾𝗌 𝖼𝖺𝗆𝖻𝗂𝖺𝗋𝗅𝖺.")
        return

    if promo_actual != 2:
        bot.send_message(
            message.chat.id,
            "𝖤𝗅 𝖼𝗈𝗆𝖺𝗇𝖽𝗈 /luckier 𝗌𝗈𝗅𝗈 𝖾𝗌𝗍á 𝖽𝗂𝗌𝗉𝗈𝗇𝗂𝖻𝗅𝖾 𝗌𝗂 𝗍𝖾 𝗍𝗈𝖼ó 𝗅𝖺 𝗉𝗋𝗈𝗆𝗈𝖼𝗂ó𝗇 𝖽𝖾 𝗂𝗇𝗏𝗂𝗍𝖺𝗋 𝖺 𝗎𝗇 𝖺𝗆𝗂𝗀𝗈."
        )
        return

    if luckier_usado == 1:
        bot.send_message(message.chat.id, "𝖸𝖺 𝗎𝗌𝖺𝗌𝗍𝖾 𝗍𝗎 ú𝗇𝗂𝖼𝗈 𝗂𝗇𝗍𝖾𝗇𝗍𝗈 𝖾𝗑𝗍𝗋𝖺 𝖼𝗈𝗇 /luckier.")
        return

    nueva_promo = sortear_promo()
    nuevo_codigo = generar_codigo_unico(nueva_promo)

    with db_lock:
        cursor.execute(
            "UPDATE usuarios SET promo_id = ?, codigo = ?, luckier_usado = 1 WHERE user_id = ?",
            (nueva_promo, nuevo_codigo, user.id)
        )
        conn.commit()

    threading.Thread(
        target=proceso_ruleta,
        args=(message.chat.id, user.id, nueva_promo, nuevo_codigo),
        daemon=True
    ).start()

@bot.message_handler(commands=["redeem"])
def cmd_redeem(message):
    user = message.from_user
    actualizar_datos_user(user)
    partes = message.text.strip().split(maxsplit=1)

    if len(partes) < 2:
        bot.send_message(message.chat.id, "𝖴𝗌𝗈 𝖼𝗈𝗋𝗋𝖾𝖼𝗍𝗈: <code>/redeem TU_CODIGO</code>")
        return

    codigo_ingresado = partes[1].strip().upper()

    with db_lock:
        cursor.execute(
            "SELECT user_id, promo_id, codigo, canjeado, compra_id, fecha_canje FROM usuarios WHERE codigo = ?",
            (codigo_ingresado,)
        )
        row = cursor.fetchone()

    if not row:
        bot.send_message(message.chat.id, "𝖤𝗅 𝖼ó𝖽𝗂𝗀𝗈 𝗂𝗇𝗀𝗋𝖾𝗌𝖺𝖽𝗈 𝗇𝗈 𝖾𝗌 𝗏á𝗅𝗂𝖽𝗈 𝗈 𝗇𝗈 𝖾𝗑𝗂𝗌𝗍𝖾.")
        return

    owner_id, promo_id, codigo_db, canjeado, compra_id, fecha_canje = row

    # Verifica que el código pertenezca al usuario y no sea robado
    if owner_id != user.id:
        bot.send_message(message.chat.id, "𝖤𝗌𝗍𝖾 𝖼ó𝖽𝗂𝗀𝗈 𝗇𝗈 𝗍𝖾 𝗉𝖾𝗋𝗍𝖾𝗇𝖾𝖼𝖾 𝗈 𝗒𝖺 𝖿𝗎𝖾 𝖺𝗌𝗂𝗀𝗇𝖺𝖽𝗈 𝖺 𝗈𝗍𝗋𝖺 𝗉𝖾𝗋𝗌𝗈𝗇𝖺.")
        return

    if canjeado == 1:
        bot.send_message(message.chat.id, "𝖤𝗌𝗍𝖾 𝖼ó𝖽𝗂𝗀𝗈 𝗒𝖺 𝖿𝗎𝖾 𝖼𝖺𝗇𝗃𝖾𝖺𝖽𝗈 𝖺𝗇𝗍𝖾𝗋𝗂𝗈𝗋𝗆𝖾𝗇𝗍𝖾.")
        return

    compra_id = generar_id_compra_unico()
    fecha_actual = obtener_hora_gmt4()

    with db_lock:
        cursor.execute(
            "UPDATE usuarios SET canjeado = 1, compra_id = ?, fecha_canje = ? WHERE user_id = ?",
            (compra_id, fecha_actual, user.id)
        )
        conn.commit()

    promo_nombre = PROMOS[promo_id]["nombre_corto"]
    usuario_display = formatear_usuario(user.username, user.first_name)

    respuesta = (
        "ㅤㅤ░.⠀۟⠀｡ㅤㅤ𝓒𝖺𝗇𝗃𝖾𝖺𝖽𝗈 𝖾𝗑𝗂𝗍𝗈𝗌𝖺𝗆𝖾𝗇𝗍𝖾!ㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤ\n\n"
        f"༶⠀𝖯𝗋𝗈𝗆𝗈𝖼𝗂ó𝗇: {promo_nombre}\n"
        f"༶⠀𝖢ó𝖽𝗂𝗀𝗈 𝖼𝖺𝗇𝗃𝖾𝖺𝖽𝗈: {codigo_db}\n"
        f"༶⠀𝖴𝗌𝗎𝖺𝗋𝗂𝗈: {usuario_display}\n"
        f"༶⠀𝖨𝖣 𝖽𝖾 𝖼𝗈𝗆𝗉𝗋𝖺: {compra_id}\n"
        f"༶⠀𝖥𝖾𝖼𝗁𝖺: {fecha_actual}\n"
        "ᬊ   𝖯𝖺𝗋𝖺 𝖿𝗂𝗇𝖺𝗅𝗂𝗓𝖺𝗋 𝗍𝗎 𝗉𝗋𝗈𝖼𝖾𝗌𝗈 𝖽𝖾 𝖼𝗈𝗆𝗉𝗋𝖺, 𝖽𝖾𝖻𝖾𝗌 𝗋𝖾𝖾𝗇𝗏𝗂𝖺𝗋𝗅𝖾 \n"
        "𝖾𝗌𝗍𝖾 𝗆𝖾𝗇𝗌𝖺𝗃𝖾 𝖺 𝗎𝗇𝖺 𝖽𝖾 𝗅𝖺𝗌 𝖺𝖽𝗆𝗂𝗇𝗌 ( @kirschteiinz & @zilbato ), 𝗊𝗎𝗂é𝗇𝖾𝗌 𝗍𝖾 𝗀𝗎𝗂𝖺𝗋á𝗇 𝖾𝗇 𝖾𝗌𝗍𝗈. 𝗋𝖾𝖼𝗎𝖾𝗋𝖽𝖺, 𝖾𝗅 𝗆𝖾𝗇𝗌𝖺𝗃𝖾 𝖽𝖾𝖻𝖾 𝗌𝖾𝗋 𝖾𝗇𝗏𝗂𝖺𝖽𝗈 𝖽𝗂𝗋𝖾𝖼𝗍𝖺𝗆𝖾𝗇𝗍𝖾 𝖽𝖾 𝖾𝗌𝗍𝖾 𝖼𝗁𝖺𝗍, 𝗌𝗂𝗇 𝗆𝗈𝖽𝗂𝖿𝗂𝖼𝖺𝗋 𝗇𝖺𝖽𝖺 𝗇𝗂 𝗈𝖼𝗎𝗅𝗍𝖺𝗋 𝖾𝗅 𝗋𝖾𝗆𝗂𝗍𝖾𝗇𝗍𝖾."
    )
    bot.send_message(message.chat.id, respuesta)

# ==========================================
# COMANDOS DE ADMINISTRADORAS
# ==========================================
@bot.message_handler(commands=["registro"])
def cmd_registro(message):
    if message.from_user.id not in ADMINS:
        return

    with db_lock:
        cursor.execute(
            "SELECT username, first_name, promo_id FROM usuarios WHERE canjeado = 1 ORDER BY rowid ASC"
        )
        filas = cursor.fetchall()

    if not filas:
        bot.send_message(message.chat.id, "𝖠ú𝗇 𝗇𝗈 𝗁𝖺𝗒 𝗌𝗎𝗌𝖼𝗋𝗂𝗉𝖼𝗂𝗈𝗇𝖾𝗌 𝗋𝖾𝖼𝗅𝖺𝗆𝖺𝖽𝖺𝗌.")
        return

    lineas = ["         ୧     ㅤㅤ  𝖲𝗎𝗌𝖼𝗋𝗂𝗉𝖼𝗂𝗈𝗇𝖾𝗌 𝗋𝖾𝖼𝗅𝖺𝗆𝖺𝖽𝖺𝗌!\n"]
    for username, first_name, promo_id in filas:
        user_str = formatear_usuario(username, first_name)
        promo_str = PROMOS[promo_id]["nombre_corto"]
        lineas.append(f"✼   {user_str}\n.°    𝗌𝗎𝗌𝖼𝗋𝗂𝗉𝖼𝗂ó𝗇: {promo_str}\n")

    # Telegram tiene un límite de 4096 caracteres por mensaje
    texto_completo = "\n".join(lineas)
    for i in range(0, len(texto_completo), 4000):
        bot.send_message(message.chat.id, texto_completo[i:i+4000])

@bot.message_handler(commands=["info"])
def cmd_info(message):
    if message.from_user.id not in ADMINS:
        return

    partes = message.text.strip().split(maxsplit=1)
    if len(partes) < 2:
        bot.send_message(message.chat.id, "𝖴𝗌𝗈: <code>/info @usuario</code> 𝗈 <code>/info ID</code>")
        return

    objetivo = partes[1].strip().lstrip("@")

    with db_lock:
        if objetivo.isdigit():
            cursor.execute(
                "SELECT user_id, username, first_name, promo_id, codigo, canjeado, compra_id, fecha_canje "
                "FROM usuarios WHERE user_id = ?",
                (int(objetivo),)
            )
        else:
            cursor.execute(
                "SELECT user_id, username, first_name, promo_id, codigo, canjeado, compra_id, fecha_canje "
                "FROM usuarios WHERE LOWER(username) = LOWER(?)",
                (objetivo,)
            )
        row = cursor.fetchone()

    if not row or row[5] != 1:
        bot.send_message(message.chat.id, "𝖤𝗌𝖾 𝗎𝗌𝗎𝖺𝗋𝗂𝗈 𝗇𝗈 𝗍𝗂𝖾𝗇𝖾 𝗇𝗂𝗇𝗀ú𝗇 𝖼ó𝖽𝗂𝗀𝗈 𝗋𝖾𝖼𝗅𝖺𝗆𝖺𝖽𝗈 𝖾𝗇 𝖾𝗅 𝗋𝖾𝗀𝗂𝗌𝗍𝗋𝗈.")
        return

    user_id, username, first_name, promo_id, codigo, _, compra_id, fecha_canje = row
    promo_nombre = PROMOS[promo_id]["nombre_corto"]
    usuario_display = formatear_usuario(username, first_name)

    respuesta = (
        "ㅤㅤㅤㅤㅤㅤ░.⠀۟⠀｡ㅤㅤ𝓤𝗌𝖾𝗋'𝗌 𝗂𝗇𝖿𝗈ㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤ\n\n"
        f"༶⠀𝖯𝗋𝗈𝗆𝗈𝖼𝗂ó𝗇: {promo_nombre}\n"
        f"༶⠀𝖢ó𝖽𝗂𝗀𝗈 𝖼𝖺𝗇𝗃𝖾𝖺𝖽𝗈: {codigo}\n"
        f"༶⠀𝖴𝗌𝗎𝖺𝗋𝗂𝗈: {usuario_display}\n"
        f"༶⠀𝖨𝖣 𝖽𝖾 𝖼𝗈𝗆𝗉𝗋𝖺: {compra_id}\n"
        f"༶⠀𝖨𝖣 𝖽𝖾𝗅 𝗎𝗌𝗎𝖺𝗋𝗂𝗈: {user_id}\n"
        f"༶⠀𝖥𝖾𝖼𝗁𝖺: {fecha_canje}"
    )
    bot.send_message(message.chat.id, respuesta)

# ==========================================
# INICIO DEL BOT
# ==========================================
if __name__ == "__main__":
    print("Bot de Cherry's iniciado correctamente...")
    bot.infinity_polling(skip_pending=True)
