from flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
    return """<html><head><title>Nitin Typing</title>
    <style>body{font-family:Arial;text-align:center;background:#eef2ff}
    h1{background:#1e40af;color:white;padding:15px}
    textarea{width:80%;height:150px;font-size:20px;padding:10px}
    button{background:#facc15;font-size:20px;padding:10px 30px;border:none;border-radius:10px}
    </style></head><body>
    <h1>NITIN TYPING - CPCT TYPING TEST</h1>
    <h2>English Typing Test</h2>
    <p>The quick brown fox jumps over the lazy dog. Practice makes a man perfect.</p>
    <textarea placeholder='Yahan Type Karo Sir...'></textarea><br><br>
    <button>START</button>
    </body></html>"""
if __name__ == '__main__':
    app.run()
