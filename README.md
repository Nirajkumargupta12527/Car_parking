# 🚗 Smart Parking Management System

## 📌 Overview

The Smart Parking Management System is a real-time solution designed to efficiently manage parking spaces in busy areas such as malls, hospitals, and commercial complexes.

This project combines **Computer Vision (YOLO models)** with a **web-based booking system** to detect, display, and manage parking slot availability dynamically.

---

## 🎯 Key Features

### 🔍 Real-Time Parking Detection

* Uses **YOLOv5 and YOLOv8** for vehicle detection
* Processes live CCTV footage
* Identifies:

  * ✅ Vacant parking slots
  * ❌ Occupied parking slots
* Enhanced accuracy using **image thresholding techniques**

---

### 🌐 Web-Based Booking System

* Displays **live parking availability**
* Allows users to:

  * Book parking slots in advance
  * View real-time slot status
  * Perform manual booking for available slots

---

### 🔄 Real-Time Synchronization (Core Feature)

* Ensures consistency between:

  * AI-based detection (CCTV)
  * User bookings (web app)
* If a slot is:

  * Booked manually → instantly marked as occupied
  * Detected occupied → updated on web interface

---

### ⏱️ Smart Booking Logic

* Flexible booking durations: **1, 2, 3, 4, 5+ hours**
* ⏳ 15-minute grace period after booking
* ❌ Auto-cancellation if user does not arrive
* 🔁 Option to extend booking time before expiry

---

## 🧠 System Architecture

1. **CCTV Camera Feed**
2. **YOLO Model Processing**
3. **Slot Detection & Classification**
4. **Backend Server**
5. **Database (Booking + Slot Status)**
6. **Web Interface (User Interaction)**

---

## ⚙️ Technologies Used

* **Computer Vision:** OpenCV, YOLOv5, YOLOv8
* **Programming Language:** Python
* **Web Development:** (Add your tech here – Flask / Django / Node.js)
* **Database:** (Add here – MongoDB / MySQL etc.)
* **Other Libraries:** NumPy, cvzone

---

## 📁 Project Structure

```
Smart-Parking-System/
│
├── main.py
├── parking_detection.py
├── web_app/
├── static/
├── templates/
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run the Project

1. Clone the repository:

```
git clone https://github.com/your-username/your-repo-name.git
```

2. Navigate to the project folder:

```
cd Smart-Parking-System
```

3. Install dependencies:

```
pip install -r requirements.txt
```

4. Run the project:

```
python main.py
```

---

## 🎥 Demo

👉 Download Video:
Carpaking video to be included in the project , you can download and copy it to the project folder and use it 
("https://drive.google.com/file/d/1Isox5Uv3SkVdcxdOC1IT_wig2SOasH-M/view?usp=drive_link")
Demo_video: to be shared 
---

## 📸 Screenshots


---

## 💡 Future Improvements

* Mobile app integration
* Payment gateway for booking
* Multi-location parking management
* Automated slot mapping using AI

---

## 👨‍💻 Author

**Niraj Kumar Gupta**

---

## ⭐ Conclusion

This project demonstrates the integration of **AI-based real-time detection** with **web-based booking systems** to solve real-world parking challenges efficiently.

---





