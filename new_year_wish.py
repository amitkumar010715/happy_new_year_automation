import asyncio
import edge_tts
import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv

# =======================
# LOAD ENV VARIABLES
# =======================
load_dotenv()

EMAIL = os.getenv("EMAIL_SENDER")
PASSWORD = os.getenv("EMAIL_PASSWORD")
recipients = [r.strip() for r in os.getenv("RECIPIENTS").split(",")]

# =======================
# TEXT FOR VOICE
# =======================
TEXT = """
Happy New Year mere dost!
Mujhe Amit hi samajhna, kyunki main Amit ki inner awaaz hoon.
Naya saal tusi sab layi khushiyan te tarakki le ke aaye.
Life ch hamesha aage vadte raho aur khul ke jeeyo.
Rab hamesha tuhade naal rahe.
"""

VOICE = "en-IN-NeerjaNeural"   # Indian female
VOICE_FILE = "happy_new_year.mp3"

# =======================
# GENERATE VOICE (EDGE TTS)
# =======================
async def generate_voice():
    communicate = edge_tts.Communicate(
        TEXT,
        VOICE,
        rate="+15%",
        volume="+0%"
    )
    await communicate.save(VOICE_FILE)

asyncio.run(generate_voice())

print("🎧 Voice generated successfully")

# =======================
# CREATE EMAIL
# =======================
msg = EmailMessage()
msg["Subject"] = "🎉 Happy New Year!"
msg["From"] = EMAIL
msg["To"] = ", ".join(recipients)

msg.set_content(
    "Happy New Year yaar 🎆\n\n"
    "Mai tumhe ek chhota sa voice message bheja hu dil se,  download kar ke play karna.\n"
    "make your resolution strong and go ahead brother😊"
)

# =======================
# ATTACH VOICE FILE
# =======================
with open(VOICE_FILE, "rb") as f:
    msg.add_attachment(
        f.read(),
        maintype="audio",
        subtype="mpeg",
        filename="Happy_New_Year.mp3"
    )

# =======================
# SEND EMAIL
# =======================
with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
    smtp.starttls()
    smtp.login(EMAIL, PASSWORD)
    smtp.send_message(msg)

print("✅ AI voice email sent successfully")
