import sys
import unittest


class FakeTraitlets:
    class Any:
        pass

    class Integer:
        def __init__(self, default_value=0):
            self.default_value = default_value

    class Bool:
        def __init__(self, default_value=False):
            self.default_value = default_value

    class Unicode:
        def __init__(self, default_value=''):
            self.default_value = default_value

    class HasTraits:
        def __init__(self, *args, **kwargs):
            for key, value in kwargs.items():
                setattr(self, key, value)

        @staticmethod
        def observe(*names):
            def decorator(fn):
                return fn
            return decorator


class FakeNumpy:
    uint8 = 'uint8'

    @staticmethod
    def empty(shape, dtype=None):
        return list(range(shape[0] * shape[1] * shape[2])) if len(shape) == 3 else []


class FakeCv2:
    CAP_GSTREAMER = 700

    class VideoCapture:
        def __init__(self, *args, **kwargs):
            raise KeyboardInterrupt('simulated interrupt')


sys.modules['traitlets'] = FakeTraitlets()
sys.modules['numpy'] = FakeNumpy()
sys.modules['cv2'] = FakeCv2()

from jetcam import csi_camera


class TestCSICameraInit(unittest.TestCase):
    def test_keyboard_interrupt_propagates(self):
        with self.assertRaises(KeyboardInterrupt):
            csi_camera.CSICamera(
                width=224, height=224, format='bgr8',
                capture_width=640, capture_height=480,
                capture_device=0, capture_fps=30
