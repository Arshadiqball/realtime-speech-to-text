import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import realtime_speech_to_text as m
class T(unittest.TestCase):
    def test_partial_then_final(self):
        buf = m.CaptionBuffer()
        buf.push("hel", False)
        buf.push("hello", True)
        self.assertEqual(buf.text(), "hello")
    def test_two_finals(self):
        buf = m.CaptionBuffer()
        buf.push("hello", True)
        buf.push("world", True)
        self.assertEqual(buf.text(), "hello world")
    def test_blank(self):
        with self.assertRaises(ValueError):
            m.CaptionBuffer().push(" ", False)
