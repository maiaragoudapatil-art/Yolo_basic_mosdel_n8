import cv2
image_path = "Roy_lee.jpg"
image = cv2.imread(image_path)
if image is None:
    print("Image not found.")
else:
    print("Image Loaded Successfully.")
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cv2.imshow("Original Image", image)
    cv2.imshow("Gray Image", gray_image)
    cv2.imwrite("output/gray_person.jpg", gray_image)
    print("Gray Image Saved Successfully.")

    cv2.waitKey(0)
    cv2.destroyAllWindows()