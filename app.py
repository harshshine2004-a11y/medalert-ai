from flask import Flask, render_template, request
import matplotlib.pyplot as plt
import pandas as pd
import smtplib
from email.mime.text import MIMEText
import pytesseract
from PIL import Image
import re
import os

app = Flask(__name__)

# Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

print(pytesseract.get_tesseract_version())

# Email tracking
email_sent = set()


# -----------------------
# Email Alert Function
# -----------------------
def send_email_alert(message):

    sender = "medalert.ai.system@gmail.com"
    password = "siwr pqpo ztop ipel"   # ⚠ replace with env variable later
    receiver = "medalert.ai.system@gmail.com"

    msg = MIMEText(message)
    msg["Subject"] = "⚠ Critical Diagnostic Alert"
    msg["From"] = sender
    msg["To"] = receiver

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587, timeout=20)
        server.starttls()
        server.login(sender, password)
        server.sendmail(sender, receiver, msg.as_string())
        server.quit()
    except Exception as e:
        print("❌ Email failed:", e)

def generate_graph(data):

    tests = data["test"]
    values = data["value"]

    plt.figure()
    plt.bar(tests, values)

    plt.xlabel("Tests")
    plt.ylabel("Values")
    plt.title("Patient Test Analytics")

    plt.xticks(rotation=30)

    plt.tight_layout()
    plt.savefig("static/graph.png")
    plt.close()

# -----------------------
# OCR
# -----------------------
def extract_text_from_image(file):
    img = Image.open(file.stream)
    text = pytesseract.image_to_string(img)
    return text.lower()


# -----------------------
# TEXT → DATA
# -----------------------
def convert_text_to_data(text):

    text = text.replace("(", " ").replace(")", " ")

    data = []

    patterns = {
        "glucose": r"(glucose)[^\d]{0,10}([\d]+\.?\d*)",
        "potassium": r"(potassium)[^\d]{0,10}([\d]+\.?\d*)",
        "hemoglobin": r"(hemoglobin|hb)[^\d]{0,10}([\d]+\.?\d*)",
        "sodium": r"(sodium)[^\d]{0,10}([\d]+\.?\d*)",
        "platelets": r"(platelets)[^\d]{0,10}([\d]+\.?\d*)",
        "wbc": r"(wbc)[^\d]{0,10}([\d]+\.?\d*)",
        "rbc": r"(rbc)[^\d]{0,10}([\d]+\.?\d*)",
        "cholesterol": r"(cholesterol)[^\d]{0,10}([\d]+\.?\d*)",
        "urea": r"(urea)[^\d]{0,10}([\d]+\.?\d*)",
        "creatinine": r"(creatinine)[^\d]{0,10}([\d]+\.?\d*)"
    }

    for test, pattern in patterns.items():
        match = re.search(pattern, text)

        if match:
            value = float(match.group(2))

            data.append({
                "patient_id": "P001",
                "test": test,
                "value": value
            })

    return pd.DataFrame(data)


# -----------------------
# Critical Check
# -----------------------
def check_critical(test, value):

    if test == "potassium" and value > 6:
        return "Critical"

    elif test == "glucose" and value > 250:
        return "Critical"

    elif test == "hemoglobin" and value < 15:   # ✅ FIXED
        return "Critical"
    
    elif test == "sodium" and value < 130 or value > 145:
        return "Critical"
    
    elif test == "platelets" and value < 150000:
        return "Critical"
    
    elif test == "wbc" and value < 4000 or value > 11000:
        return "Critical"
    
    elif test == "rbc" and value < 3.5 or value > 5.5:
        return "Critical"

    return "Normal"


# -----------------------
# Risk Level
# -----------------------
def get_risk(test, value, status):

    if status == "Critical":
        return "High"

    elif test == "glucose" and value > 180:
        return "Medium"
    
    elif test == "hemoglobin" and value < 12:
        return "Medium"
    
    elif test == "sodium" and (value < 135 or value > 140):
        return "Medium"
    
    elif test == "platelets" and value < 200000:
        return "Medium"
    
    elif test == "wbc" and (value < 5000 or value > 10000):
        return "Medium"
    
    elif test == "rbc" and (value < 4.0 or value > 5.0):
        return "Medium"
    
    elif test == "cholesterol" and value > 200:
        return "Medium"
     
    return "Low"


# -----------------------
# Process Data
# -----------------------
def process_data(data):

    alerts = []
    critical_count = 0

    for _, row in data.iterrows():

        status = check_critical(row["test"], row["value"])
        risk = get_risk(row["test"], row["value"], status)

        if status == "Critical":
            critical_count += 1

            alert_id = f"{row['patient_id']}_{row['test']}"

            if alert_id not in email_sent:

                message = f"""
Critical Lab Alert

Patient ID: {row['patient_id']}
Test: {row['test']}
Value: {row['value']}
"""

                send_email_alert(message)
                email_sent.add(alert_id)

        alerts.append({
            "patient": row["patient_id"],
            "test": row["test"],
            "value": row["value"],
            "status": status,
            "risk": risk
        })

    return alerts, critical_count


# -----------------------
# HOME PAGE
# -----------------------
@app.route("/")
def index():
    return render_template("index.html", alerts=[], critical_count=0, normal_count=0)


# -----------------------
# UPLOAD ROUTE
# -----------------------
@app.route("/upload", methods=["POST"])
def upload():
    
    file = request.files["file"]

    if not file:
        return "❌ No file uploaded"

    filename = file.filename.lower()

    # CSV
    if filename.endswith(".csv"):
        data = pd.read_csv(file)
        data.columns = data.columns.str.lower()   # ✅ SAFE FIX

    # IMAGE
    elif filename.endswith(".jpg") or filename.endswith(".png"):
        text = extract_text_from_image(file)
        print("Extracted Text:", text)

        data = convert_text_to_data(text)

        if data.empty:
            return "❌ No valid data found in image"

    else:
        return "❌ Only CSV or JPG/PNG allowed"

    alerts, critical_count = process_data(data)
    generate_graph(data)

    normal_count = len(alerts) - critical_count

    return render_template(
        "index.html",
        alerts=alerts,
        critical_count=critical_count,
        normal_count=normal_count
    )

@app.route("/patient/<patient_id>")
def patient_detail(patient_id):

    # Dummy data (abhi ke liye)
    patient_data = {
        "id": patient_id,
        "name": "Rahul Sharma",
        "age": 35,
        "gender": "Male",
        "mobile": "9876543210",
        "address": "Delhi",
        "doctor": "Dr. Mehta",
        "disease": "Diabetes",
        "tests": ["Glucose", "Hb", "WBC"],
        "medicines": ["Metformin", "Insulin"]
    }

    return render_template("patient.html", data=patient_data)

# -----------------------
# RUN
# -----------------------
if __name__ == "__main__":
    app.run(debug=True)