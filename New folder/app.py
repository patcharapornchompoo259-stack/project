from flask import Flask, request, Response, jsonify
import os
import uuid

app = Flask(__name__)

# จำกัดขนาดภาพ 5 MB
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

# ตั้งค่าความปลอดภัย
API_KEY = os.environ.get("ESP32_API_KEY", "YOUR_SECRET_KEY")

# URL ของ Server
PUBLIC_URL = os.environ.get(
    "PUBLIC_HTTPS_URL",
    "https://YOUR-SERVER.onrender.com"
).rstrip("/")

# โฟลเดอร์เก็บภาพ
UPLOAD_FOLDER = "static/captures"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ---------- รับภาพจาก ESP32-CAM ----------
@app.route("/upload", methods=["POST"])
def upload():

    # ตรวจสอบ API Key
    if request.headers.get("X-API-Key") != API_KEY:
        return jsonify({"error": "Unauthorized"}), 401

    # รับข้อมูลภาพ
    image_data = request.get_data()

    if not image_data:
        return jsonify({"error": "No image received"}), 400

    # ตรวจสอบว่าเป็นไฟล์ JPEG
    if not image_data.startswith(b"\xff\xd8\xff"):
        return jsonify({"error": "Invalid JPEG"}), 400

    # ตั้งชื่อไฟล์ใหม่
    filename = str(uuid.uuid4()) + ".jpg"

    filepath = os.path.join(UPLOAD_FOLDER, filename)

    # บันทึกภาพ
    with open(filepath, "wb") as file:
        file.write(image_data)

    # สร้าง URL สำหรับเปิดดูภาพ
    image_url = PUBLIC_URL + "/" + filepath

    print("Image saved:", image_url)

    # ส่ง URL กลับไปให้ ESP32-CAM
    return Response(image_url, mimetype="text/plain")


# ---------- เปิดดูภาพ ----------
@app.route("/static/captures/<filename>")
def view_image(filename):

    from flask import send_from_directory

    return send_from_directory(
        UPLOAD_FOLDER,
        filename
    )


# ---------- ตรวจสอบ Server ----------
@app.route("/")
def home():
    return "Smoke Detector Server is Running!"


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)void setup() {
  // put your setup code here, to run once:

}

void loop() {
  // put your main code here, to run repeatedly:

}
