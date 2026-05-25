"""
Flask server for the Emotion Detector application.
Provides endpoints for analyzing emotions in text and rendering the web UI.
"""
from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")

@app.route("/emotionDetector")
def emotion_detector_endpoint():
    """
    Endpoint that processes emotion detection requests from the frontend UI.
    Returns a formatted sentence of emotion scores or an error message.
    """
    text_to_analyze = request.args.get("textToAnalyze")

    # If the input is empty or blank
    if not text_to_analyze or not text_to_analyze.strip():
        return "Invalid text! Please try again!"

    # Call the emotion detection function
    response = emotion_detector(text_to_analyze)

    # If dominant_emotion is None (indicating an API error or bad request)
    dominant_emotion = response.get("dominant_emotion")
    if dominant_emotion is None:
        return "Invalid text! Please try again!"

    # Format the response sentence exactly as required by the course rubric
    response_msg = (
        f"For the given statement, the system response is "
        f"'anger': {response['anger']}, 'disgust': {response['disgust']}, "
        f"'fear': {response['fear']}, 'joy': {response['joy']} and "
        f"'sadness': {response['sadness']}. "
        f"The dominant emotion is {dominant_emotion}."
    )
    return response_msg

@app.route("/")
def render_index_page():
    """
    Renders the main index page (index.html).
    """
    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
