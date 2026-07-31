import sys
import unittest
from unittest.mock import MagicMock

# Mock cv2 before importing jetcam camera modules so the tests do not
# require a real camera or a GStreamer pipeline.
cv2_mock = MagicMock()
cv2_mock.CAP_GSTREAMER = 600
cv2_mock.VideoCapture.return_value.read.return_value = (True, None)

sys.modules['cv2'] = cv2_mock

from jetcam.csi_camera import CSICamera


class TestCSICamera(unittest.TestCase):
    def setUp(self):
        cv2_mock.reset_mock()
        cv2_mock.VideoCapture.return_value.read.return_value = (True, None)

    def test_gst_str_contains_sensor_capture_and_output_dimensions(self):
        camera = CSICamera(
            width=224, height=224,
            capture_device=1,
            capture_fps=30,
            capture_width=640, capture_height=480
        )
        gst = camera._gst_str()
        self.assertIn('sensor-id=1', gst)
        self.assertIn('width=640', gst)
        self.assertIn('height=480', gst)
        self.assertIn('framerate=(fraction)30/1', gst)
        self.assertIn('width=(int)224', gst)
        self.assertIn('height=(int)224', gst)

    def test_read_raises_when_capture_returns_false(self):
        camera = CSICamera(width=224, height=224, capture_device=0)
        cv2_mock.VideoCapture.return_value.read.return_value = (False, None)
        with self.assertRaises(RuntimeError):
            camera._read()
