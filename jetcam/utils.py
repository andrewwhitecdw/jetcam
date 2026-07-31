import cv2


def bgr8_to_jpeg(value, quality=75):
    success, buffer = cv2.imencode('.jpg', value, [int(cv2.IMWRITE_JPEG_QUALITY), quality])
    if not success:
        raise RuntimeError('Could not encode image to JPEG')
    return bytes(buffer)