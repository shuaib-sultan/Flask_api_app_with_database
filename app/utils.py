from flask import jsonify

def response(message,status=200,data=None):
  if data:
    return jsonify({"message":message ,"data":data}),status
  return jsonify({"message":message}),status

def error(mes,statu=404,data=None):
  js_error={"error messagee ":mes}
  if data:
    js_error["data"]=data
  return jsonify(js_error),statu