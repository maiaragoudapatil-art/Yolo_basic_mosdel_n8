import cv2

image_path = "p4.jpg"
image = cv2.imread(image_path)

# Check if image is loaded
if image is None:
    print("Image not found.")
else:
    resized_image = cv2.resize(image, (150, 150))
    print("Image Loaded Successfully\n")
    print("Shape :", resized_image.shape)
    print("Height :", resized_image.shape[0])
    print("Width :", resized_image.shape[1])
    print("Channels :", resized_image.shape[2])
    print("Total Pixels :", resized_image.size)
    print("Data Type :", image.dtype)
    cv2.imshow("Image", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()