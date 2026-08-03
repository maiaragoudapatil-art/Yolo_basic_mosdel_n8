import os

# Ask the user whether to use the default image folder
choice = input("Use default image folder? (y/n): ")

if choice.lower() == "y":
    image_folder = "image"

    if not os.path.isdir(image_folder):
        raise FileNotFoundError(f"Image folder not found: {image_folder}")

    image_list = [
        f for f in os.listdir(image_folder)
        if f.lower().endswith((".jpg", ".jpeg", ".png"))
    ]

    if len(image_list) == 0:
        raise FileNotFoundError("No images found in the images folder.")

    image_path = os.path.join(image_folder, image_list[0])
    print("Using Default Image:", image_path)

else:

    image_path = input("Enter Image Path: ")