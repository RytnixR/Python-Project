import cv2
import os

# Use the dynamic path to ensure OpenCV always finds your image
script_dir = os.path.dirname(os.path.abspath(__file__))
image_path = os.path.join(script_dir, "cllge_logo.png")

# Read the image
src = cv2.imread(image_path, cv2.IMREAD_UNCHANGED)

# 1. SAFETY CHECK (Prevents crashes at 'src.shape')
if src is None:
    print(f"Error: Could not read the image. Looked in: {image_path}")
else:
    # Display the original image
    cv2.imshow("Original", src)

    # Resize logic (Your code!)
    scale_percent = 50
    width = int(src.shape[1] * scale_percent / 100)
    height = int(src.shape[0] * scale_percent / 100)
    dsize = (width, height)

    # Create the resized image
    output = cv2.resize(src, dsize)
    
    # Let's actually show the resized image on screen too so you can see the difference
    cv2.imshow("Resized (50%)", output)

    # Save the output
    save_path = 'D:/cv2-resize-image-50.png'
    success = cv2.imwrite(save_path, output)
    
    if success:
        print(f"Success! Resized image saved to: {save_path}")
    else:
        print("Warning: Could not save the image. Make sure the D:/ drive exists and is writable.")

    # 2. PROPER CLEANUP
    cv2.waitKey(0)
    cv2.destroyAllWindows()