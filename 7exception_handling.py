from ultralytics import YOLO
import cv2
import os

def load_model():
    return YOLO("yolov8n.pt")


# Detect Image
def detect_image(model, image_path):
    results = model(image_path)
    image = results[0].plot()
    cv2.imshow("YOLO Detection", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# Main Function
def main():
    model = load_model()
    default_image = "images/person.jpg"
    choice = input("Use Default Image? (y/n): ")
    try:
        # Case 1 : User enters image path
        if choice.lower() == "n":
            image_path = input("Enter Image Path : ")
            if not os.path.isfile(image_path):
                raise FileNotFoundError("Image not found.")
        # Case 2 : Use default image
        else:

            image_path = default_image
            print("Using Default Image :", image_path)
        detect_image(model, image_path)
    except FileNotFoundError as e:
        print("Error :", e)
    except Exception as e:
        print("Unexpected Error :", e)
        
    else:
        print("Detection Completed Successfully.")
    finally:
        print("Program Ended.")


main()