from flask import Flask 
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow 
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
import os 

app = Flask(__name__)

basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'app.sqlite')
db = SQLAlchemy(app)
ma = Marshmallow(app)

class Guide(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))
    content = db.Column(db.String(144))

    def __init__(self, title, content):
        self.title = title
        self.content = content

class GuideSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Guide
        load_instance = True

guide_schema = GuideSchema()
guides_schema = GuideSchema(many=True)

if __name__ == '__main__':
    app.run(debug=True)