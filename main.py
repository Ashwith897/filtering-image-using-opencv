import cv2
import numpy as np
def apply_color_filter(image,filter_type):
    filter_image = image.copy()
    if filter_type == 'red_tint':
        filter_image[:, :, 1] = 0
        filter_image[:, :, 0] = 0
    elif filter_type == 'green_tint':
        filter_image[:, :, 0] = 0
        filter_image[:, :, 2] = 0
    elif filter_type == 'blue_tint':
        filter_image[:, :, 1] = 0
        filter_image[:, :, 2] = 0
    elif filter_type == 'increase_red':
        filter_image[:, :, 2] = cv2.add(filter_image[:, :, 2], 50)
    elif filter_type == 'decrease_blue':
        filter_image[:, :, 0] = cv2.add(filter_image[:, :, 0], 50)
    return filter_image   

image_path = 'example.jpg'
image = cv2.imread(image_path)

if image is None:
    print("Error: Could not read the image.")
else:
    filter_type = 'original'
    print("Select a filter to apply:")
    print("1. Original")
    print("2. Red Tint")
    print("3. Green Tint")
    print("4. Blue Tint")
    print("5. increase the red intensity")
    print("6. decrease the blue intensity")
    print("7. quit")
    
    while True:
        filtered_image = apply_color_filter(image, filter_type)
        cv2.imshow('Filtered Image', filtered_image)
        key = cv2.waitKey(0) & 0xFF

        if key == ord('1'):
            filter_type = 'original'
        elif key == ord('2'):
            filter_type = 'red_tint'
        elif key == ord('3'):
            filter_type = 'green_tint'
        elif key == ord('4'):
            filter_type = 'blue_tint'
        elif key == ord('5'):
            filter_type = 'increase_red'
        elif key == ord('6'):
            filter_type = 'decrease_blue'
        elif key == ord('7'):
            break
        else:
            print("Invalid key pressed. Please try again.")

    cv2.destroyAllWindows()