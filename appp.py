from flask import Flask, request, jsonify
import xmltodict

app = Flask(__name__)

@app.route('/xml-to-json', methods=['POST'])
def xml_to_json():
    xml_data = request.data

    try:
        parsed = xmltodict.parse(xml_data)
        return jsonify(parsed)
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)