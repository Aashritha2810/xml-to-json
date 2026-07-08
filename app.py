from flask import Flask, jsonify
app=Flask(__name__)

@app.route('/hello')
def home():
    return "hello"

@app.route('/api')
def data():
    return jsonify({
        "name" : "aash",
        "age" : 18,
        "job" : "intern"
    })
if __name__=='__main__':
    app.run(debug= True)

