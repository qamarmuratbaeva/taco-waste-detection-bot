import glob
import os
import time
import cv2
import telebot
from ultralytics import YOLO

# Ashıq repozitoriya ushın qáwipsiz úlgi: iske túsirgende óz tokenińizdi qoyıń
BOT_TOKEN = os.getenv("BOT_TOKEN", "SIZDIŃ_BOT_TOKENIŃIZDI_BUL_JERGE_QOYIŃ")

# 1. Google Drive yamasa /content ishinen oqıtılǵan modeldi izlew
found_weights = glob.glob("/content/drive/MyDrive/**/*best.pt", recursive=True)
if not found_weights:
  found_weights = glob.glob("/content/**/*best.pt", recursive=True)
if not found_weights:
  found_weights = glob.glob("/content/drive/MyDrive/**/*last.pt", recursive=True)
if not found_weights:
  found_weights = glob.glob("/content/**/*last.pt", recursive=True)

if found_weights:
  MODEL_PATH = found_weights[0]
  print(f"Oqıtılǵan model tabıldı: {MODEL_PATH}")
else:
  MODEL_PATH = "/content/drive/MyDrive/taco_detector/best.pt"
  print(f"Kórsetilgen jol qollanıladı: {MODEL_PATH}")

if not os.path.exists(MODEL_PATH):
  raise FileNotFoundError(
      f"Model faylı tabılmadı: {MODEL_PATH}. best.pt jolın tekseriń."
  )

bot = telebot.TeleBot(BOT_TOKEN)
model = YOLO(MODEL_PATH)


@bot.message_handler(commands=["start"])
def welcome(message):
  bot.reply_to(
      message,
      "Sálem! Tábiyiy ortalıqtaǵı súwretlerde shıǵındılardı anıqlawshı"
      " @Tabiyortaliqti_bot xızmetine xosh keldińiz.\nShıǵındı túsken súwretti"
      " jiberiń!",
  )


@bot.message_handler(content_types=["photo"])
def detect_waste(message):
  status_msg = bot.reply_to(message, "Súwret analizlenbekte, kúte turıń...")

  try:
    file_info = bot.get_file(message.photo[-1].file_id)
    downloaded_file = bot.download_file(file_info.file_path)

    uid = message.from_user.id
    input_path = f"/content/input_{uid}.jpg"
    output_path = f"/content/output_{uid}.jpg"

    with open(input_path, "wb") as f:
      f.write(downloaded_file)

    results = model.predict(source=input_path, conf=0.25)
    annotated_img = results[0].plot()
    cv2.imwrite(output_path, annotated_img)

    boxes = results[0].boxes
    if len(boxes) == 0:
      bot.edit_message_text(
          "Súwretten shıǵındı tabılmadı. Basqa súwret jiberip kóriń.",
          chat_id=message.chat.id,
          message_id=status_msg.message_id,
      )
      return

    detected_classes = [model.names[int(c)] for c in boxes.cls]
    counts = {name: detected_classes.count(name) for name in set(detected_classes)}
    details = "\n".join([f"• {k}: {v} dana" for k, v in counts.items()])

    bot.delete_message(message.chat.id, status_msg.message_id)
    with open(output_path, "rb") as photo:
      bot.send_photo(
          message.chat.id,
          photo,
          caption=(
              f"✅ Anıqlanǵan shıǵındılar (jámi {len(boxes)}):\n{details}"
          ),
      )
  except Exception as e:
    bot.edit_message_text(
        f"Qátelik júz berdi: {e}",
        chat_id=message.chat.id,
        message_id=status_msg.message_id,
    )


print("Bot iske tústi! Telegram-da súwret jiberip tekseriń...")
while True:
  try:
    bot.infinity_polling(none_stop=True, interval=2, timeout=30)
  except Exception as e:
    print(f"Baylanıs waqtınsha úzildi, 3 sekundtan soń qayta jalǵanadı: {e}")
    time.sleep(3)
