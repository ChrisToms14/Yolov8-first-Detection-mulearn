# YOLOv8 Object Detection – Starter Project

This repository showcases a **beginner-friendly object detection project** built using **YOLOv8**. The aim is to demonstrate how to perform inference with a pre-trained model and visualize detection results with minimal setup.

This project was completed as part of the **µLearn AI Quickstart Task**.

---

## 🔍 Project Summary

In this project, I:

- Utilized the **YOLOv8 nano (YOLOv8n)** pre-trained model from the `ultralytics` library  
- Performed object detection on a sample image  
- Generated an output image with bounding boxes (`results.jpg`)  
- Included optional support for **real-time webcam detection**

The project is intentionally kept simple to help beginners understand the YOLOv8 workflow.

---

## 📂 Project Structure

```text
your-repo-name/
│── detect.py          # Script for image-based YOLOv8 inference
│── requirements.txt   # Required Python libraries
│── results.jpg        # Output image with detected objects
│── README.md          # Project documentation
```
## 🛠 Requirements

- Python 3.8+
- `ultralytics`
- `opencv-python` (required only for webcam detection)

**Dependencies listed in `requirements.txt`:**
- `ultralytics`
- `opencv-python`

##  🚀 Installation & Setup

### 1. Create and activate a virtual environment

```bash
python -m venv venv
```
- For Windows:
  ```bash
  venv\Scripts\activate
  ```
- For MAC:
  ```bash
  source venv/bin/activate
  ```

### 2. Create and activate a virtual environment

```bash
python -m pip install -r requirements.txt
```

### 3. Running YOLOv8 Detection

```bash
python detect.py
```
- This will: Load the YOLOv8n model -> Perform detection on the bus image -> Save output as results.jpg
- You will find results.jpg in the root of your repository.

## 🧠 Model Information

This project uses **YOLOv8n**, the nano variant of YOLOv8, which is:

- Lightweight  
- Fast  
- Suitable for low-resource systems  
- Ideal for learning and experimentation  

---

## ✅ Output

- `results.jpg` displays detected objects with bounding boxes  
- You can test custom images by updating the image path in the script  
