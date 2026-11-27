
from flask import Flask, render_template, request
import requests
import ipaddress

app = Flask(__name__)

@app.route("/")
def home():
    ip = request.remote_addr

    result = None
    error = None

    try:
        address = ipaddress.ip_address(ip)

        if not address.is_global:
            error = "Бул локалдык IP. Коомдук IP менен текшерүү керек."
        else:
            response = requests.get(
                f"https://ipwho.is/{ip}",
                timeout=10
            )
            data = response.json()

            if data.get("success"):
                result = data
            else:
                error = "Жайгашкан жер табылган жок."

    except Exception:
        error = "Маалыматты алуу мүмкүн болгон жок."

    return render_template(
        "index.html",
        ip=ip,
        result=result,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)
