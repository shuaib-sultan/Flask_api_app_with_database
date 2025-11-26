from .utils import error
def error_handler(app):
  """
  Function to register the error of app.
  """
  @app.errorhandler(404)
  def not_found(e):
    return error("Not found the url wronge .",404)
  @app.errorhandler(500)
  def servier_error(e):
    return error("some thing with our servir try agien soory.",500) 
