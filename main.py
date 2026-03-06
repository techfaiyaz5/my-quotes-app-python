from flask import Flask
import random

app = Flask(__name__)

# Quotes ki list
quotes = [
    "Learning Docker is like gaining a superpower!",
    "Containers are the future of DevOps.",
    "Code once, run anywhere - that's the Docker way.",
    "Faiyyaz, you are doing great with Python and Docker!"
]

@app.route('/')
def index():
    # Randomly ek quote select karega
    quote = random.choice(quotes)
    return f"""
    <html>
        <body style="text-align: center; padding-top: 50px; font-family: Arial;">
            <h1>Daily Docker Quote</h1>
            <h2 style="color: #2496ed;">{quote}</h2>
            <p>Refresh the page for a new quote!</p>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)