# Smart Access Control with Face Recognition & RFID  

This project combines **Computer Vision** and **IoT (Raspberry Pi)** to create a **smart access control system**.  
It allows opening a door automatically when a **recognized face** is detected.  
If the face is not recognized, the system falls back to **RFID card authentication**.  

---

## 🚀 Features  
- 🔍 **Face Recognition** using YOLO & MediaPipe.  
- 🎥 Real-time camera streaming and detection with OpenCV.  
- 🔐 **RFID card authentication** as a backup method.  
- 🚪 Control of door opening via Raspberry Pi GPIO.  
- 🌐 Communication between a **PC client** (vision detection) and a **Django server** hosted on Raspberry Pi.  

---

## 🛠️ Tech Stack  
- **Python** (OpenCV, MediaPipe, YOLOv8, Requests)  
- **Django** (Backend API)  
- **Raspberry Pi** (GPIO, RFID module, Ultrasonic sensor)  
- **Hardware**: USB Camera, RFID reader, LEDs, Buzzer  

---

## ⚙️ How It Works  
1. The **PC camera** detects faces in real time.  
2. If the detected face matches an allowed user, a POST request is sent to the Raspberry Pi Django server.  
3. The **Raspberry Pi** triggers the door mechanism (simulated with LED + GPIO).  
4. If the face is unknown → The system requests **RFID card authentication**.  

---

## 📂 Project Structure  
```
📁 smart-access-control
 ┣ 📂 backend_rpi/         # Django project running on Raspberry Pi
 ┣ 📂 vision_client/       # Python scripts for YOLO & MediaPipe face detection
 ┣ README.md               # Documentation
 ┗ requirements.txt        # Dependencies
```

---

## ▶️ Demo  
(Insert here a **GIF** or **short video** of the project in action)

---

## ⚡ Setup & Installation  

### 1. Clone the repo  
```bash
git clone https://github.com/yourusername/smart-access-control.git
cd smart-access-control
```

### 2. Install dependencies  
```bash
pip install -r requirements.txt
```

### 3. Run the PC Vision Client  
```bash
cd vision_client
python main.py
```

### 4. Run the Django server on Raspberry Pi  
```bash
cd backend_rpi
python manage.py runserver 0.0.0.0:8000
```

---

## 🧑‍💻 Author  
Developed by **Mohammed Imad Eddine Kadri**  
- 🌐 [LinkedIn](https://www.linkedin.com/in/mohammed-imad-eddine-kadri-76192b337/)  
- 💻 AI & IoT Enthusiast | Computer Vision | Full-Stack Developer  

---

## ⭐ Contribute  
If you like this project, don't forget to **star ⭐ the repo** and share your thoughts!  
