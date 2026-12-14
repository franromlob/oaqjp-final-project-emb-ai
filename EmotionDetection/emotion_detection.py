"""Emotion detection module based on the Watson NLP EmotionPredict service."""
import json

import requests  # Library to send HTTP requests


def emotion_detector(text_to_analyze):
    """Analyze the emotions expressed in a text.

    Args:
        text_to_analyze (str): The text to be analyzed.

    Returns:
        dict: The scores for anger, disgust, fear, joy and sadness,
        plus 'dominant_emotion' (the emotion with the highest score).
    """
    # URL of the Watson NLP EmotionPredict service
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    # Headers: id of the emotion model to use
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    # Input JSON: the text wrapped in a "raw_document" object
    myobj = {"raw_document": {"text": text_to_analyze}}

    # Send a POST request to the service with the url, json and headers
    response = requests.post(url, json=myobj, headers=header)

    # Convert the response text (a JSON string) into a Python dictionary
    data = json.loads(response.text)

    # Navigate the nested structure to reach the emotion scores:
    # data -> "emotionPredictions" (list) -> [0] (first item) -> "emotion" (dict)
    emotion_scores = data["emotionPredictions"][0]["emotion"]

    # Dominant emotion: the key whose value (score) is the highest
    dominant_emotion = max(emotion_scores, key=emotion_scores.get)

    # Required output format: the 5 scores plus the dominant emotion
    emotions = {
        'anger': emotion_scores["anger"],
        'disgust': emotion_scores["disgust"],
        'fear': emotion_scores["fear"],
        'joy': emotion_scores["joy"],
        'sadness': emotion_scores["sadness"],
        'dominant_emotion': dominant_emotion
    }

    # Return the formatted output
    return emotions
