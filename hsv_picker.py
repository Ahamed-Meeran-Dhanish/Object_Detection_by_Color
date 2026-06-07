import cv2
import numpy as np

def nothing(x):
    pass

# Open your webcam (0 is usually the default laptop camera)
cap = cv2.VideoCapture(0)

# Create a window for our sliders
cv2.namedWindow('Trackbars')

# Create Trackbars for minimum and maximum HSV values
# Note: In OpenCV, Hue max is 179. Saturation and Value max are 255.
cv2.createTrackbar('HMin', 'Trackbars', 0, 179, nothing)
cv2.createTrackbar('SMin', 'Trackbars', 0, 255, nothing)
cv2.createTrackbar('VMin', 'Trackbars', 0, 255, nothing)
cv2.createTrackbar('HMax', 'Trackbars', 179, 179, nothing)
cv2.createTrackbar('SMax', 'Trackbars', 255, 255, nothing)
cv2.createTrackbar('VMax', 'Trackbars', 255, 255, nothing)

print("Press 'q' to quit and print your final values to the terminal!")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert the frame to HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Get the current positions of all the trackbars
    hMin = cv2.getTrackbarPos('HMin', 'Trackbars')
    sMin = cv2.getTrackbarPos('SMin', 'Trackbars')
    vMin = cv2.getTrackbarPos('VMin', 'Trackbars')
    hMax = cv2.getTrackbarPos('HMax', 'Trackbars')
    sMax = cv2.getTrackbarPos('SMax', 'Trackbars')
    vMax = cv2.getTrackbarPos('VMax', 'Trackbars')

    # Create the upper and lower bounds based on the sliders
    lower = np.array([hMin, sMin, vMin])
    upper = np.array([hMax, sMax, vMax])

    # Create the mask
    mask = cv2.inRange(hsv, lower, upper)
    
    # Show the results
    cv2.imshow('Original Camera', frame)
    cv2.imshow('Mask (Tune until your object is pure white!)', mask)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("\n--- COPY THESE VALUES INTO YOUR MAIN CODE ---")
        print(f"Lower Bound: ({hMin}, {sMin}, {vMin})")
        print(f"Upper Bound: ({hMax}, {sMax}, {vMax})")
        break

cap.release()
cv2.destroyAllWindows()