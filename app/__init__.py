from flask import Flask
from .routes import note
def create_app():
  app=Flask(__name__)
  app.register_blueprint(note)
  return app