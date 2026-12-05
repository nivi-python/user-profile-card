from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    name = ""
    bio = ""
    image = ""
    skill = ""

    if request.method == "POST":
        name = request.form.get("name", "")
        bio = request.form.get("bio", "")
        image = request.form.get("image", "")
        skill = request.form.get("skill", "")

    with open("index.html") as f:
        template = f.read()

    card = ""
    if name:
        card = f"""
        <div class="card">
            <img src="{image or 'https://via.placeholder.com/150'}">
            <h2>{name}</h2>
            <p>{bio}</p>
            <span class="badge">{skill}</span>
        </div>
        """

    html = template.replace("{{CARD}}", card)
    html = html.replace("{{NAME}}", name)
    return html

if __name__ == "__main__":
    app.run(debug=True)
