from ultralytics import YOLO
import cv2

# Load YOLOv8 Model
model = YOLO("yolov8n.pt")

# Image Path
image_path = "Roy_Lee.jpg"
results = model(image_path)

# Get image with bounding boxes
result_image = results[0].plot()

# Resize image
result_image = cv2.resize(result_image, (800, 600))

# Show image
cv2.imshow("YOLO Detection", result_image)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Save image
cv2.imwrite("output/detected_person.jpg", result_image)

print("Detection Completed.")