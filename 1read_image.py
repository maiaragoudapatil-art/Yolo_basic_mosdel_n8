import cv2

image_path = "p4.jpg"
image = cv2.imread(image_path)

# Check whether image is loaded or not
if image is None:
    print("Image not found.")
else:
    print("Image loaded successfully.")

    cv2.imshow("Original Image", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()