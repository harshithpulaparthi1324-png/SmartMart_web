from flask import render_template, request
from backend import app, initialize, recommend

# Create the sample catalog whenever the web service starts.
initialize()


@app.get("/")
def home():
    result = recommend()
    if isinstance(result, tuple):
        products, error = [], "Please enter a valid budget."
    else:
        products, error = result.get_json(), ""
    return render_template(
        "home.html",
        products=products,
        error=error,
        search=request.args.get("search", ""),
        budget=request.args.get("budget", ""),
        interest=request.args.get("interest", "All"),
        category=request.args.get("category", "All"),
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
