from flask import Flask, render_template_string
from datetime import date

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>NOVA AI TIPS</title>
<style>
body{background:#080d12;color:white;font-family:Arial;margin:0;padding:20px}
header{text-align:center;padding:25px;color:#00e6a0}
.card{background:#121d27;border:1px solid #263a43;border-radius:15px;padding:17px;margin:12px 0}
.match{display:flex;justify-content:space-between;align-items:center;gap:8px}
.pick{color:#00e6a0;font-weight:bold}
.odds{background:#193b35;padding:10px;border-radius:8px}
button{background:#00d99a;border:0;padding:14px;border-radius:10px;width:100%;font-weight:bold}
small{color:#9aabb5}
</style>
</head>
<body>
<header>
<h1>NOVA <span style="color:white">AI TIPS</span></h1>
<p>DAILY FOOTBALL PREDICTIONS</p>
</header>
<div class="card" style="text-align:center">
<h2>قسيمة اليوم</h2>
<p>{{ today }}</p>
<p>اختيارات اليوم: 6 مباريات</p>
</div>
{% for i in range(1,7) %}
<div class="card">
<div class="match">
<div>المباراة {{ i }}</div>
<div class="odds">بانتظار المباريات</div>
</div>
<p class="pick">التوقع: سيتم التحديد بعد ربط بيانات المباريات</p>
<small>تحليل NOVA AI</small>
</div>
{% endfor %}
<div class="card">
<h3>الأود التراكمي</h3>
<h2 style="color:#00e6a0">بانتظار الاختيارات</h2>
</div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML, today=date.today())

app.run(host="0.0.0.0", port=int(__import__("os").environ.get("PORT",5000)))
