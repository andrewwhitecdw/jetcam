import sys
import threading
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


sys.modules['traitlets'] = FakeTraitlets()
sys.modules['numpy'] = FakeNumpy()

from jetcam.camera import Camera


class DummyCamera(Camera):
    def _read(self):
        return 'frame'


class TestCameraThread(unittest.TestCase):
    def test_capture_thread_is_daemon(self):
        cam = DummyCamera(width=10, height=10, format='bgr8')
        cam._on_running({'new': True, 'old': False})
        self.assertIsInstance(cam.thread, threading.Thread)
        self.assertTrue(cam.thread.daemon)
