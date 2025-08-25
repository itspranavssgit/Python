import cv2
import imageio

cap = cv2.VideoCapture(0)  
images = []

print("Press 's' to save a frame, 'q' to quit and save the GIF.")

while True:
    success, img = cap.read()
    if not success:
        print("Failed to capture frame.")
        break

    cv2.imshow('Image', img)
    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):
        break
    elif key == ord('s'):
        print("Frame saved.")
        images.append(img)

cap.release()
cv2.destroyAllWindows()

if images:
    with imageio.get_writer('create_gif.gif', mode='I') as writer:
        for img in images:
            img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            writer.append_data(img)
    print("GIF created: create_gif.gif")
else:
    print("No images captured. GIF not created.")
