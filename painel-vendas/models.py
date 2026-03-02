from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

class Venda (db.Model):
    id = db.Column(db.Integer, primary_key=true)
    produto = db.Column(db.String(100), nullable= false)
    valor = db.Column(db.Float, nullable= false)
    quantidade = db.Column(db.Integer, nullable= false)
    data = db.Column(db.String(20), nullable= false)

    def _repr_(self):
        return f'<venda {self.produto}>'