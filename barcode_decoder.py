import cv2
from pyzbar.pyzbar import decode

# Path to your barcode image
image_path = "dc475bf0-f001-496b-bf82-1c3117d16bf7.png"

# Load image
img = cv2.imread(image_path)

# Decode barcodes
decoded_objects = decode(img)

# Print results
if decoded_objects:
    for obj in decoded_objects:
        print("Type:", obj.type)
        print("Data:", obj.data.decode("utf-8"))
else:
    print("No barcode detected.")
