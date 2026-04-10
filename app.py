import requests
from flask import Flask, render_template, request, jsonify
from urllib.parse import quote

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/update_bio', methods=['POST'])
def update_bio():
    data = request.json
    token = data.get('token')
    bio_text = data.get('bio')
    
    if not token or not bio_text:
        return jsonify({"status": "error", "message": "Fields cannot be empty!"})

    # Bio text lai URL friendly banauna encoding gareko
    encoded_bio = quote(bio_text)
    api_url = f"https://sb-x-ff-bio.vercel.app/eat_to_bio?eat_token={token}&bio={encoded_bio}"
    
    try:
        response = requests.get(api_url, timeout=10)
        # Yadi API le status code 200 dinchha bhane success manne
        if response.status_code == 200:
            return jsonify({"status": "success", "message": "Bio Updated Successfully!"})
        else:
            return jsonify({"status": "error", "message": f"Failed (Code: {response.status_code})"})
    except Exception as e:
        return jsonify({"status": "error", "message": "Connection Timeout!"})

if __name__ == '__main__':
    app.run(debug=True)
