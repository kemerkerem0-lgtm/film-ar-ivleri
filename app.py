from flask import Flask, render_template, request, redirect
import random

app = Flask(__name__)

film_onerileri = [
    "Inception", "the dark knight", "interstellar", "spider-man", "the matrix", "the godfather", "pulp fiction", "the shawshank redemption"

]

film_notlari = []

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        film_adi = request.form['film_adi']
        film_notu = request.form['film_notu']
        film_notlari.append((film_adi, film_notu))
        return redirect('/')

    random_film = random.choice(film_onerileri)
    return render_template('index.html', film=random_film, notlar=film_notlari)

if __name__ == '__main__':
    app.run(debug=True)