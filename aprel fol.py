from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("""
<!DOCTYPE html>
<html>
<head>
    <title>Checking Rewards...</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: #0d0d0d;
            color: white;
            text-align: center;
        }
        .screen {
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            height: 100vh;
        }
        .loading {
            font-size: 22px;
            margin-bottom: 20px;
        }
        .bar {
            width: 200px;
            height: 10px;
            background: #333;
            border-radius: 5px;
            overflow: hidden;
            margin-bottom: 30px;
        }
        .progress {
            width: 0%;
            height: 100%;
            background: lime;
            animation: load 3s forwards;
        }
        @keyframes load {
            to { width: 100%; }
        }
        button {
            padding: 15px 30px;
            font-size: 18px;
            background: gold;
            border: none;
            border-radius: 8px;
            cursor: pointer;
        }
        iframe {
            width: 100vw;
            height: 100vh;
            border: none;
        }
    </style>
</head>
<body>

<div id="loadingScreen" class="screen">
    <div class="loading">Checking eligibility...</div>
    <div class="bar"><div class="progress"></div></div>
    <button onclick="reveal()">Claim Reward</button>
</div>

<script>
function reveal() {
    document.body.innerHTML = `
        <iframe
            src="https://www.youtube.com/embed/yEh_4GqXqFc?autoplay=1&mute=1&controls=0&rel=0"
            allow="autoplay; encrypted-media"
            allowfullscreen>
        </iframe>
    `;
}
</script>

</body>
</html>
""")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)