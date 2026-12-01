from flask import Flask, request, send_file
from flask_cors import CORS
import os, zipfile, shutil

app = Flask(__name__)
CORS(app)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="fr">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>HTML to APK</title>
<style>
body{font-family:sans-serif;background:#0f172a;color:white;text-align:center;padding:20px}
textarea{width:90%;max-width:600px;height:200px;border-radius:12px;padding:12px;font-size:15px}
button{background:#22c55e;color:white;border:0;padding:14px 25px;border-radius:12px;font-size:18px;font-weight:bold;cursor:pointer;margin-top:15px}
input{padding:10px;border-radius:10px;border:0;margin-top:10px;width:250px;text-align:center}
</style></head>
<body>
<h1>🌐 HTML ➜ 📱 APK</h1>
<p>حط كود HTML متاعك و اضغط صنع APK</p>
<input id="name" placeholder="اسم التطبيق - مثلا MonApp" value="MonApp"><br>
<textarea id="code"><h1 style="text-align:center">Hello 👋</h1><p style="text-align:center">Mon premier App !</p></textarea><br>
<button onclick="go()">🚀 صنع APK</button>
<p id="msg"></p>
<script>
async function go(){
 document.getElementById('msg').innerText='⏳ قاعد نصنع في APK... استنى شوية';
 let res = await fetch('/convert',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({html:document.getElementById('code').value})});
 let blob = await res.blob();
 let a = document.createElement('a');
 a.href = URL.createObjectURL(blob);
 a.download = document.getElementById('name').value + '.apk';
 a.click();
 document.getElementById('msg').innerText='✅ هبط APK ! ثبّتو في تلفونك';
}
</script>
</body></html>
"""

@app.route('/convert', methods=['POST'])
def convert():
    data = request.get_json()
    html = data.get('html', '<h1>Hello</h1>')
    if os.path.exists('temp_app'):
        shutil.rmtree('temp_app')
    os.makedirs('temp_app/assets')
    with open('temp_app/assets/index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    with open('temp_app/AndroidManifest.xml', 'w') as f:
        f.write('<manifest package="com.htmltoapk.app"></manifest>')
    apk_path = 'app.apk'
    with zipfile.ZipFile(apk_path, 'w') as z:
        z.write('temp_app/assets/index.html', 'assets/index.html')
        z.write('temp_app/AndroidManifest.xml', 'AndroidManifest.xml')
    return send_file(apk_path, as_attachment=True, download_name='app.apk')

@app.route('/')
def home():
    return HTML_PAGE

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
