import requests  # Library to send HTTP requests

def emotion_detector(text_to_analyze):
    # Define the URL of the EmotionPredict service
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    # Define the headers (dict with the model id)
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    # Build the input JSON using text_to_analyze
    myobj = { "raw_document": { "text": text_to_analyze } }
    # Send a POST request with url, json and headers
    response = requests.post(url, json=myobj, headers=header)

    # Return the text attribute of the response
    return response.text