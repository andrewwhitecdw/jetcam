import sys
import unittest


class FakeBuffer:
    def __init__(self, data, params=None):
        self.data = data
        self.params = params

    def __bytes__(self):
        return bytes(self.data)


_calls = []
_succeed = True


def fake_imencode(ext, arr, params=None):
    _calls.append((ext, arr, params))
    if _succeed:
        return True, FakeBuffer(b'jpeg-data', params)
    else:
        return False, None


class FakeCv2:
    IMWRITE_JPEG_QUALITY = 1
    imencode = staticmethod(fake_imencode)


sys.modules['cv2'] = FakeCv2()

from jetcam import utils


class TestUtils(unittest.TestCase):
    def test_bgr8_to_jpeg_uses_quality(self):
        global _succeed
        _succeed = True
        _calls.clear()
        utils.bgr8_to_jpeg(b'frame', quality=42)
        self.assertEqual(len(_calls), 1)
        ext, arr, params = _calls[0]
        self.assertEqual(ext, '.jpg')
        self.assertEqual(arr, b'frame')
        self.assertIsNotNone(params)
        self.assertEqual(params, [1, 42])

    def test_bgr8_to_jpeg_raises_on_failure(self):
        global _succeed
        _succeed = False
        try:
            with self.assertRaises(RuntimeError):
                utils.bgr8_to_jpeg(b'frame')
