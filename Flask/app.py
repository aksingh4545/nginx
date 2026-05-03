from flask import Flask,jsonify,request
from flask_cors import CORS

app=Flask(__name__)
CORS(app)

notes = [
    {"id": 1, "title": "Learn Flask"},
    {"id": 2, "title": "Build an API"},
]

@app.get("/app/notes")
def list_notes():
    return jsonify(notes)

if __name__=="__main__":
    app.run(debug=True)