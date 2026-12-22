import string, random
from flask import Flask, request, redirect, render_template, url_for, abort
from models import db, URL

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///shortener.db'
db.init_app(app)

with app.app_context():
    db.create_all()

def generar_codigo(longitud=6):
    caracteres = string.ascii_letters + string.digits
    while True:
        codigo = ''.join(random.choices(caracteres, k=longitud))
        if not URL.query.filter_by(short_code=codigo).first():
            return codigo  # te aseguras que no se repita

@app.route('/', methods=['GET', 'POST'])
def index():
    short_url = None
    if request.method == 'POST':
        original_url = request.form['url']
        codigo = generar_codigo()
        nueva = URL(short_code=codigo, original_url=original_url)
        db.session.add(nueva)
        db.session.commit()
        short_url = request.host_url + codigo
    return render_template('index.html', short_url=short_url)

@app.route('/<codigo>')
def redirigir(codigo):
    url_obj = URL.query.filter_by(short_code=codigo).first()
    if url_obj is None:
        abort(404)
    url_obj.clicks += 1
    db.session.commit()
    return redirect(url_obj.original_url)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)