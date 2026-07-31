import cv2


def bgr8_to_jpeg(value, quality=75):
    return bytes(cv2.imencode('.jpg', value, [int(cv2.IMWRITE_JPEG_QUALITY), quality])[1])