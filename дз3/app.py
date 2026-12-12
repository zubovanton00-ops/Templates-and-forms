
from flask import Flask, render_template, request

app = Flask(__name__)
NOTES = {} 

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/notes', methods=['GET', 'POST'])
def notes():
    if request.method == 'POST':
        title = request.form.get('note_title', '').strip()
        text = request.form.get('note_text', '').strip()
        if title and text:
            NOTES[title] = text
    return render_template('notes.html', notes=NOTES)

if __name__ == '__main__':
    app.run(debug=True)