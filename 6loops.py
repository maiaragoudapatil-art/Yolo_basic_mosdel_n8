from ultralytics import YOLO
import os

def load_model():
    return YOLO("yolov8n.pt")

def main():

    model = load_model()
    image_folder = "image"

    # Get all files from the folder
    image_list = os.listdir(image_folder)

    # enumerate() gives both the number and the filename.
    for number, image_name in enumerate(image_list, start=1):
        print(f"\nImage {number}: {image_name}")

        # CONTINUE Skip files that are not image files.
        if not image_name.lower().endswith((".jpg", ".jpeg", ".png")):
            print("Skipped (Not an Image File)")
            continue

        # Create full image path
        image_path = os.path.join(image_folder, image_name)
        # Detect Objects
        results = model(image_path)

        # Count detected objects
        total_objects = len(results[0].boxes)
        print(f"Objects Detected : {total_objects}")
    print("\nAll Valid Images Processed Successfully.")


# Run Program
main()