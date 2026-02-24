from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("pages/home.html")

@app.route("/about")
def about():
    return render_template("pages/about.html")

@app.route("/pendidikan")
def pendidikan():
    return render_template("pages/pendidikan.html")

@app.route("/pengalaman")
def pengalaman():
    return render_template("pages/pengalaman.html")

@app.route("/skills")
def skills():
    return render_template("pages/skills.html")

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    return render_template('pages/contact.html')

@app.route("/dokumen")
def dokumen():
    return render_template("pages/dokumen.html")

if __name__ == "__main__":
    app.run(debug=True)
