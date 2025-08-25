from flask import Flask, request, jsonify
from opennsfw2 import predict_image
import os

app = Flask(__name__)

@app.route('/moderate', methods=['POST'])
def moderate_image():
    if 'image' not in request.files:
        return jsonify({'error': 'No image uploaded'}), 400

    image = request.files['image']
    image_path = os.path.join('/tmp', image.filename)
    image.save(image_path)

    nsfw_score = predict_image(image_path)  # returns float
    if nsfw_score is None:
        return jsonify({'error': 'Failed to predict image NSFW score'}), 500

    nsfw_score_percent = nsfw_score * 100  # convert to percentage

    os.remove(image_path)
    return jsonify({'nsfw_score_percent': nsfw_score_percent})



if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
