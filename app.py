from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>DevOps Demo Dashboard</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #1e3c72, #2a5298);
                margin: 0;
                padding: 50px;
                text-align: center;
            }

            .container {
                background: white;
                max-width: 750px;
                margin: auto;
                padding: 40px;
                border-radius: 15px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.3);
            }

            h1 {
                color: #1e3c72;
            }

            .status {
                color: green;
                font-size: 22px;
                font-weight: bold;
            }

            .pipeline {
                margin-top: 30px;
                padding: 20px;
                background: #f4f6f8;
                border-radius: 10px;
            }

            .stage {
                display: inline-block;
                margin: 8px;
                padding: 12px 18px;
                background: #2a5298;
                color: white;
                border-radius: 8px;
            }

            .arrow {
                font-size: 20px;
                color: #555;
            }
        </style>
    </head>

    <body>
        <div class="container">

            <h1>DevOps Practical Demo</h1>

            <p class="status">
                Application Running Successfully
            </p>

            <h2>Version 1.0</h2>

            <div class="pipeline">
                <h3>Automated CI Pipeline</h3>

                <span class="stage">Git</span>
                <span class="arrow">→</span>

                <span class="stage">GitHub</span>
                <span class="arrow">→</span>

                <span class="stage">Automated Test</span>
                <span class="arrow">→</span>

                <span class="stage">Docker Build</span>

                <p>
                    Code Change → Validation → Build → Deployable Artifact
                </p>
            </div>

            <p>
                Built as part of our DevOps Learning Journey
            </p>

        </div>
    </body>
    </html>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "UP",
        "application": "DevOps Demo App",
        "version": "1.0"
    })


if __name__ == "__main__":
    app.run(debug=True)