# minimal_app.py
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return 'Crop Prediction System - Working!'

@app.route('/qr_code_page')
def qr_code_page():
    return render_template('simple_qr.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)