from flask import Flask, render_template, request
import requests

app = Flask(__name__)

def generate_recipe(ingredients, model='llama3'):
    if not ingredients.strip():
        return "Please enter ingredients."

    prompt = (
        "You are a helpful chef. Generate a detailed and easy-to-follow recipe using the following ingredients:\n"
        f"{ingredients}\n"
        "Respond in the following format:\n\n"
        "Recipe Title:\nIngredients:\nInstructions:"
    )

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "stream": False
        }
    )

    if response.status_code == 200:
        return response.json()["response"].strip()
    else:
        return "Error generating recipe."

@app.route("/", methods=["GET", "POST"])
def index():
    recipe = ""
    if request.method == "POST":
        ingredients = request.form["ingredients"]
        recipe = generate_recipe(ingredients)
    return render_template("index.html", recipe=recipe)

if __name__ == "__main__":
    app.run(debug=True)
