from flask import Flask, render_template, request, redirect, url_for
from models import db, Venda

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# criar banco
with app.app_context():
    db.create_all()

# 🔹 listar vendas
@app.route('/')
def index():
    vendas = Venda.query.all()
    return render_template('index.html', vendas=vendas)

# 🔹 cadastrar venda
@app.route('/nova', methods=['GET', 'POST'])
def nova_venda():
    if request.method == 'POST':
        venda = Venda(
            produto=request.form['produto'],
            valor=float(request.form['valor']),
            quantidade=int(request.form['quantidade']),
            data=request.form['data']
        )
        db.session.add(venda)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('form.html')

# 🔹 deletar
@app.route('/deletar/<int:id>')
def deletar(id):
    venda = Venda.query.get_or_404(id)
    db.session.delete(venda)
    db.session.commit()
    return redirect(url_for('index'))

# 🔹 editar
@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    venda = Venda.query.get_or_404(id)
    if request.method == 'POST':
        venda.produto = request.form['produto']
        venda.valor = float(request.form['valor'])
        venda.quantidade = int(request.form['quantidade'])
        venda.data = request.form['data']
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('form.html', venda=venda)

if __name__ == '__main__':
    app.run(debug=True)
#dashboard
@app.route('/dashboard')
def dashboard():
    vendas= venda.query.all()

    total_vendas = len(vendas)
    faturamento_total= sum(v.valor * v.quantidade for v in vendas)

    #vendas por mes
    vendas_por_mes = {}
    for v in vendas:
        mes= v.data[:7] #yyyy-mm
        vendas_por_mes[mes] = vendas_por_mes.get(mes. 0) + (v.valor *v.quantidade)

    labels = list(vendas_por_mes.keys())
    valores = list(vendas_por_mes.values())

    return render_template(
        'dashboard.html' , 
        total_vendas = total_vendas,
        faturamento_total = faturamento_total,
        labels= labels,
        valores= valores

    )