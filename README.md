🏥 **MedAlert AI** – Smart Critical Diagnostic Alert System

🚀 Overview

MedAlert AI is an intelligent healthcare monitoring system that analyzes medical reports (CSV, Image, PDF) and automatically detects critical patient conditions. It uses OCR and rule-based AI to extract diagnostic data and generate real-time alerts.

The system helps doctors and hospitals quickly identify high-risk patients and take immediate action.

---

💡 Key Features

- 📄 Upload Lab Reports (CSV, Image, PDF)
- 🤖 AI-based Data Extraction (OCR using Tesseract)
- ⚠️ Automatic Critical Condition Detection
- 📧 Real-time Email Alerts for critical cases
- 📊 Interactive Dashboard with Analytics
- 👨‍⚕️ Patient Detail View (clickable Patient ID)
- 🧠 Risk Level Classification (Low / Medium / High)
- 🧾 Supports multiple medical parameters:
  - Hemoglobin (Hb)
  - Glucose
  - Potassium
  - WBC, Platelets, RBC indices (extendable)

---

🛠️ Technologies Used

- Backend: Python, Flask
- Frontend: HTML, CSS, JavaScript
- AI / OCR: Tesseract OCR (pytesseract)
- Data Processing: Pandas
- Visualization: Chart.js
- Email Alerts: SMTP (Gmail Server)
- Image Processing: Pillow

---

⚙️ System Architecture

User Upload (CSV/Image/PDF)
        ↓
Text Extraction (OCR / PDF Parser)
        ↓
Data Processing (Regex + Pandas)
        ↓
Critical Detection Engine
        ↓
Email Alert System
        ↓
Dashboard Visualization

---

📂 Project Structure

medalert-ai/
│
├── app.py
├── dataset.csv
├── templates/
│   ├── index.html
│   ├── patient.html
│
├── static/
│   ├── graph.png
│   ├── graph.js
│
└── README.md

---

▶️ How to Run

1️⃣ Clone Repository

git clone https://github.com/harshshine2004-a11y/medalert-ai.git
cd medalert-ai

2️⃣ Install Dependencies

pip install flask pandas pytesseract pillow pdfplumber matplotlib

3️⃣ Install Tesseract OCR

Download from: https://github.com/tesseract-ocr/tesseract
Update path in code:

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

4️⃣ Run Application

python app.py

5️⃣ Open in Browser

http://127.0.0.1:5000

---

📊 How It Works

1. Upload a medical report (image, PDF, or CSV)
2. System extracts text using OCR
3. AI logic identifies medical values
4. Critical conditions are detected
5. Email alert is sent instantly
6. Dashboard updates with patient data

---

⚠️ Critical Detection Logic

Parameter| Condition
---
Hemoglobin | < 12

Glucose | > 250

Potassium | > 6

---

📸 Screenshots

- Dashboard View
- Upload Feature
- Patient Detail Page
- Alert System

(Add your screenshots here)

---

🔮 Future Enhancements

- 🧠 Machine Learning-based prediction
- 📱 Mobile App Integration
- ☁️ Cloud Deployment (AWS / Azure)
- 🔐 Authentication System
- 📊 Advanced Analytics Dashboard

---

🌍 Healthcare Impact

- Faster diagnosis of critical patients
- Reduced manual effort for doctors
- Improved patient safety
- Scalable for hospitals and labs

---

👨‍💻 Author

Harsh Kumar
---
💡 Developer | 🚀 Innovator

---

⭐ Support

If you like this project, give it a ⭐ on GitHub!
