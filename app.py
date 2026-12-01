from flask import Flask, request, send_file
from flask_cors import CORS
import os, zipfile, shutil

app = Flask(__name__)
CORS(app)

@app.route('/convert', methods=['POST'])
def convert():
    data = request.get_json()
    html = data.get('html', '<h1>Hello</h1>')
    app_name = data.get('appName', 'MonApp')

    if os.path.exists('temp_app'):
        shutil.rmtree('temp_app')
    os.makedirs('temp_app/assets', exist_ok=True)

    with open('temp_app/assets/index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    with open('temp_app/AndroidManifest.xml', 'w') as f:
        f.write(f'<manifest package="com.htmltoapk.{app_name}"></manifest>')

    apk_path = f'{app_name}.apk'
    with zipfile.ZipFile(apk_path, 'w') as z:
        z.write('temp_app/assets/index.html', 'assets/index.html')
        z.write('temp_app/AndroidManifest.xml', 'AndroidManifest.xml')

    return send_file(apk_path, as_attachment=True, download_name=f'{app_name}.apk')

@app.route('/')
def home():
    return "Serveur HTMLtoAPK OK ✅"

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)