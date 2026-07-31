import sys
import unittest
from unittest.mock import MagicMock

cv2_mock = MagicMock()
cv2_mock.imencode.return_value = (True, bytearray(b'fakejpeg'))
cv2_mock.IMWRITE_JPEG_QUALITY = 1
sys.modules['cv2'] = cv2_mock

from jetcam.utils import bgr8_to_jpeg


class TestBgr8ToJpeg(unittest.TestCase):
    def test_quality_parameter_is_used(self):
        bgr8_to_jpeg(None, quality=50)
        cv2_mock.imencode.assert_called_once()
        args = cv2_mock.imencode.call_args[0]
        self.assertEqual(args[0], '.jpg')
        self.assertEqual(args[2], [1, 50])

