from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route('/', methods=['POST'])
def callback():
    data = request.json
    try:
        print(f"Data: {data}")
        file_url = data["data"]["file"]
        filename = request.args.get("filename")

        # Download the file
        response = requests.get(file_url)
        with open(f"trimmed_images/{filename}", "wb") as f:
                f.write(response.content)

        return jsonify({'message': 'Watermark removed successfully'}), 200
    except Exception as e:
        print(f"Error: {e}")
        print(f"Filename: {request.args.get('filename')}")
        return jsonify({'message': 'Error removing watermark'}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
