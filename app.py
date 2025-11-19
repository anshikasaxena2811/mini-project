from flask import Flask, render_template, request
from spellchecker import SpellChecker

app = Flask(__name__)
spell = SpellChecker()

def check_sentence(sentence: str):
    words = sentence.strip().lower().split()
    misspelled = spell.unknown(words)
    result = {}
    for word in misspelled:
        result[word] = list(spell.candidates(word))
    return result

@app.route("/")
def home():
    result = "Success"
    return render_template('index.html', result=result)  # ✅ Pass variables here

@app.route("/getstarted", methods=["GET", "POST"])
def getstarted():
    result_text = None
    if request.method == "POST":
        sentence = request.form["sentence"]
        misspelled_words = check_sentence(sentence)

        if not misspelled_words:
            result_text = "✅ All words are spelled correctly!"
        else:
            result_text = "❌ Found misspelled words:<br>"
            for word, suggestions in misspelled_words.items():
                result_text += f"&nbsp;&nbsp; '{word}' → Suggestions: {', '.join(suggestions)}<br>"

    return render_template("getstarted.html", result=result_text)

if __name__ == "__main__":
    app.run(debug=True)
