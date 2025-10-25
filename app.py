from flask import Flask, render_template, request, jsonify, send_file
import itertools
import io
import zxcvbn

app = Flask(__name__)

# ---------- Password Strength Analyzer ----------
import re
from flask import Flask, render_template, request, jsonify
import zxcvbn

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze_password():
    data = request.get_json()
    password = data.get('password', '').strip()

    if len(password) < 8:
        return jsonify({
            "score_text": "Too Short",
            "feedback": "Password must be at least 8 characters long.",
            "color": "danger"
        })

    # Rule-based checks
    feedback_list = []
    if not re.search(r"[A-Z]", password):
        feedback_list.append("Add at least one uppercase letter.")
    if not re.search(r"[a-z]", password):
        feedback_list.append("Add at least one lowercase letter.")
    if not re.search(r"[0-9]", password):
        feedback_list.append("Add at least one number.")
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        feedback_list.append("Add at least one special character.")

    # zxcvbn base score
    result = zxcvbn.zxcvbn(password)
    base_score = result['score']  # 0-4

    # Deduct points for missing rules
    deductions = len(feedback_list)
    final_score = max(base_score - deductions, 0)

    score_text = ["Very Weak", "Weak", "Fair", "Strong", "Very Strong"][final_score]
    color_map = ["danger", "danger", "warning", "info", "success"][final_score]

    feedback_text = "; ".join(feedback_list) if feedback_list else "Good password structure!"

    return jsonify({
        "score_text": score_text,   # <-- Frontend expects this key
        "feedback": feedback_text,
        "color": color_map
    })


# ---------- Custom Wordlist Generator ----------
@app.route('/generate', methods=['POST'])
def generate_wordlist():
    data = request.get_json()
    name = data.get('name', '')
    pet = data.get('pet', '')
    date = data.get('date', '')

    words = [name, pet, date]
    words = [w for w in words if w]  # remove empty

    if not words:
        return jsonify({"error": "No input provided"}), 400

    variations = set()

    # Base combinations
    for combo_len in range(1, len(words) + 1):
        for combo in itertools.permutations(words, combo_len):
            joined = ''.join(combo)
            variations.update({
                joined,
                joined.lower(),
                joined.title(),
                joined + "123",
                joined + "2025",
                joined + "!",
                joined.replace('a', '@').replace('o', '0')
            })

    # Filter minimum 8 characters
    filtered = [w for w in variations if len(w) >= 8]

    buffer = io.StringIO("\n".join(filtered))
    return send_file(
        io.BytesIO(buffer.getvalue().encode()),
        mimetype='text/plain',
        as_attachment=True,
        download_name='custom_wordlist.txt'
    )


if __name__ == '__main__':
    app.run(debug=True)
