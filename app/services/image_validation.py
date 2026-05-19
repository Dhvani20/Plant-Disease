import cv2

def is_valid_image(image_path):
    """
    Validates if the image is suitable for processing.
    Checks for general blurriness and extreme brightness/darkness.
    """
    try:
        img = cv2.imread(image_path)
        if img is None:
            print(f"Debug [Validation]: Failed to load image {image_path}")
            return False

        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # Check brightness
        mean_brightness = cv2.mean(gray)[0]
        print(f"Debug [Validation]: Mean brightness: {mean_brightness:.2f}")
        # Relaxed brightness thresholds
        if mean_brightness < 10 or mean_brightness > 250:
            print("Debug [Validation]: Image rejected due to extreme brightness/darkness.")
            return False

        # Check blur using Laplacian variance
        variance = cv2.Laplacian(gray, cv2.CV_64F).var()
        print(f"Debug [Validation]: Laplacian variance (blur measure): {variance:.2f}")
        # Relaxed blur threshold
        if variance < 20:
            print("Debug [Validation]: Image rejected due to extreme blurriness.")
            return False

        return True
    except Exception as e:
        print(f"Debug [Validation]: Error validating image: {str(e)}")
        return False
