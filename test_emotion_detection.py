"""Unit tests for the EmotionDetection package."""
import unittest

from EmotionDetection import emotion_detector


class TestEmotionDetection(unittest.TestCase):
    """Check that emotion_detector returns the expected dominant emotion."""

    def test_joy_emotion_detector(self):
        """A joyful statement must have 'joy' as dominant emotion."""
        result = emotion_detector("I am glad this happened")
        self.assertEqual(result["dominant_emotion"], "joy")

    def test_anger_emotion_detector(self):
        """An angry statement must have 'anger' as dominant emotion."""
        result = emotion_detector("I am really mad about this")
        self.assertEqual(result["dominant_emotion"], "anger")

    def test_disgust_emotion_detector(self):
        """A disgusted statement must have 'disgust' as dominant emotion."""
        result = emotion_detector("I feel disgusted just hearing about this")
        self.assertEqual(result["dominant_emotion"], "disgust")

    def test_sadness_emotion_detector(self):
        """A sad statement must have 'sadness' as dominant emotion."""
        result = emotion_detector("I am so sad about this")
        self.assertEqual(result["dominant_emotion"], "sadness")

    def test_fear_emotion_detector(self):
        """A fearful statement must have 'fear' as dominant emotion."""
        result = emotion_detector("I am really afraid that this will happen")
        self.assertEqual(result["dominant_emotion"], "fear")


if __name__ == "__main__":
    unittest.main()
