from flask import jsonify

def response(message,status=200,data=None):
  '''
  Function responses on success requests .
  params:
  message the message of result .
  statur it's the status_code of request.
  data   the result data.
  '''
  if data:
    return jsonify({"message":message ,"data":data}),status
  return jsonify({"message":message}),status

def error(mes,statu=404,data=None):
  '''
  Function responses on error requests .
  params:
  message the message of result .
  statur it's the status_code of request.
  data   the result data.
  '''
  js_error={"error messagee ":mes}
  if data:
    js_error["data"]=data
  return jsonify(js_error),statu

def check_syntax(data):
  '''Function to check if title and content of note is exists in request.'''
  if "title" in data.keys() and "content" in data.keys():
    return False
  return True


def check_empty(title,content):
  '''Function to check if the title or content of note is empty or not. '''
  if not title and not content:
    return False
  return True

