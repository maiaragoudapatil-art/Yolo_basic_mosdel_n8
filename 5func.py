from ultralytics import YOLO
import cv2

# Load YOLO Model
def load_model():
    model = YOLO("yolov8n.pt")
    return model

# Get Image Path
def get_image_path():
    image_path = "street image.jpg"
    return image_path

# Detect Objects
def detect_objects(model, image_path):
    results = model(image_path)
    return results

# Print Detected Objects
def display_results(results):

    print("\nDetected Objects")
    for box in results[0].boxes:
        class_id = int(box.cls[0])
        confidence = float(box.conf[0])
        class_name = results[0].names[class_id]

        print(f"Object      : {class_name}")
        print(f"Confidence  : {confidence:.2f}")
        print("-----------------------")


# Count Objects
def object_count(results):
    total = len(results[0].boxes)
    print(f"Total Objects Detected : {total}")

# Resize Image
def resize_image(image):
    image = cv2.resize(image, (900, 700))
    return image


# Show Image
def show_image(image):

    cv2.namedWindow("YOLO Detection", cv2.WINDOW_NORMAL)
    cv2.imshow("YOLO Detection", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# Save Image
def save_image(image):
    cv2.imwrite("output/detected_person.jpg", image)
    print("Image Saved Successfully.")

# Main Function
def main():
    model = load_model()
    image_path = get_image_path()
    results = detect_objects(model, image_path)
    display_results(results)
    object_count(results)
    result_image = results[0].plot()
    result_image = resize_image(result_image)
    show_image(result_image)
    save_image(result_image)
    print("\nDetection Completed Successfully.")


# Start Program
main()