from flask import Flask, request, jsonify
from utils import calculate_cosine_similarity, highlight_matching_text
import joblib

app = Flask(__name__)
model = joblib.load('plagiarism_model.pkl')

@app.route('/check_plagiarism', methods=['POST'])
def check():
    file1 = request.files['original']
    file2 = request.files['submission']
    text1 = file1.read().decode('utf-8')
    text2 = file2.read().decode('utf-8')
    similarity = calculate_cosine_similarity(text1, text2)
    prediction = model.predict([[similarity]])[0] 
    probability = model.predict_proba([[similarity]])[0][1]
    highlighted1, highlighted2 = highlight_matching_text(text1, text2)

    return jsonify({
        "similarity_score":round(similarity, 4),
        "is_plagiarized": bool(prediction),
        "plagiarism_probability": round(probability, 4),
        "highlighted_original": highlighted1,
        "highlighted_submission": highlighted2
    })
if __name__ == '__main__':
    app.run(host="0.0.0.0",debug=True, port=5000)