from ultralytics import YOLO

# Initialize the YOLOv8 nano model
yolo_model = YOLO("yolov8n.pt")

# Perform object detection on a sample image
detection_results = yolo_model("https://ultralytics.com/images/bus.jpg")

# Save the detected output image
detection_results[0].save(filename="results.jpg")

print("Object detection completed. Output saved as results.jpg")
