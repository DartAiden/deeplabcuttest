import cv2
import numpy as np

try:
    # Create a blank image (white background)
    img = np.zeros((300, 500, 3), dtype=np.uint8) + 255

    # Draw a red rectangle on the image
    cv2.rectangle(img, (50, 50), (450, 250), (0, 0, 255), 2)

    # Put some text on the image
    cv2.putText(img, "OpenCV Test Script", (100, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)

    # Display the image
    cv2.imshow("OpenCV Test", img)

    # Wait for a key press and then close the window
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    print("OpenCV test script executed successfully.")

except Exception as e:
    print(f"An error occurred: {e}")
    print("OpenCV might not be installed correctly or there's an issue with your environment.")
