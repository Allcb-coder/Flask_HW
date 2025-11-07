from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)

advertisements = {}
ad_id_counter = 1


def validate_advertisement_data(data, required_fields=['title', 'description', 'owner']):
    for field in required_fields:
        if field not in data or not data[field].strip():
            return False, f"Missing or empty field: {field}"
    return True, ""


@app.route('/ads', methods=['POST'])
def create_advertisement():
    global ad_id_counter
    data = request.get_json()

    is_valid, error_message = validate_advertisement_data(data)
    if not is_valid:
        return jsonify({'error': error_message}), 400

    new_ad = {
        'id': ad_id_counter,
        'title': data['title'],
        'description': data['description'],
        'owner': data['owner'],
        'created_date': datetime.now().isoformat()
    }

    advertisements[ad_id_counter] = new_ad
    ad_id_counter += 1

    return jsonify(new_ad), 201


@app.route('/ads/<int:ad_id>', methods=['GET'])
def get_advertisement(ad_id):
    ad = advertisements.get(ad_id)
    if not ad:
        return jsonify({'error': 'Advertisement not found'}), 404
    return jsonify(ad)


@app.route('/ads/<int:ad_id>', methods=['PUT'])
def update_advertisement(ad_id):
    if ad_id not in advertisements:
        return jsonify({'error': 'Advertisement not found'}), 404

    data = request.get_json()
    ad = advertisements[ad_id]

    if 'title' in data and data['title'].strip():
        ad['title'] = data['title']
    if 'description' in data and data['description'].strip():
        ad['description'] = data['description']
    if 'owner' in data and data['owner'].strip():
        ad['owner'] = data['owner']

    return jsonify(ad)


@app.route('/ads/<int:ad_id>', methods=['DELETE'])
def delete_advertisement(ad_id):
    if ad_id not in advertisements:
        return jsonify({'error': 'Advertisement not found'}), 404

    deleted_ad = advertisements.pop(ad_id)
    return jsonify({'message': 'Advertisement deleted successfully', 'ad': deleted_ad})


@app.route('/ads', methods=['GET'])
def get_all_advertisements():
    return jsonify(list(advertisements.values()))


@app.route('/')
def home():
    return jsonify({'message': 'Flask Ads API is running!', 'status': 'OK'})


if __name__ == '__main__':
    print("🚀 Starting Flask server on http://127.0.0.1:5001")
    print("📝 Test with: curl http://127.0.0.1:5001/ads")
    app.run(debug=True, host='127.0.0.1', port=5001)