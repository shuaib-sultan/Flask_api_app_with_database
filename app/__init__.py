from flask import Flask
from .routes import note
from .app_error import error_handler
def create_app():
  app=Flask(__name__)
  app.register_blueprint(note)
  error_handler(app)
  return app