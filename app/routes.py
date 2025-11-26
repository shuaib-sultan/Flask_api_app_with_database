from flask import Blueprint ,request
from .utils import response,error,check_empty,check_syntax
from .database import *

"""
This is code to build APIs within flask , to apply (CURD) on notes.
V2 i try to clean code limit the read complixte and add database excptions .
"""
note=Blueprint("note",__name__,url_prefix="/note")

@note.route("/",methods=["GET"])
def get_notes():
  '''Function to get all the notes in database of server.'''
  data_note= return_all()
  if isinstance(data_note,str):
    return error(data_note,500,[])
  if not data_note:
    return response("There no note in oure system yet.")
  return response("All notes in our system .",200,data_note)

@note.route("/<int:id>",methods=["GET"])
def get_by_id(id):
  '''Function to get note depends on its id .'''
  data_note=return_by_id(id)
  if isinstance(data_note,str):
    return error(data_note,500,[])
  if not data_note:
    return error("This id is not in our system try agein .",404)
  return response(f"This is the note with the {id}",200,data_note)

@note.route("/",methods=["POST"])
def put():
    '''Function to add note to the database of server.'''
    new_data= request.get_json()
    if not check_syntax(new_data):
      return error(mes="Invalid syntax .",
                    statu=400,
                    data={"right syntax ": {"title":"your note title.","content":"your note content."}})
    if not check_empty(new_data["title"],new_data["content"]):
      return error("The title or content of note is empty rewrite it and try agien .",400)
    new_note =add_row(new_data)
    if isinstance(new_note,str):
      return error(new_note,500,[])
    return response("The note add successfully .",201,new_note )

@note.route("/<int:id>",methods=["PUT"])
def update_note(id):
  '''Function to update note in database of server depends on its id .'''
  new_data=request.get_json()
  if not new_data:
    return error("The data is empty soory try agien ",400)
  if not check_syntax(new_data):
    return error(mes="Invalid syntax .",
                    statu=400,
                    data={"right syntax ": {"title":"your note title.","content":"your note content."}})
  if not check_empty(new_data['title'],new_data['content'] ):
    return error("The title or content of note is empty rewrite it and try agien .",400)
  data=update_rows(id,new_data)
  if isinstance(data,str):
    return error(data,500,[])
  return response(f"The not with id {id} is updated successfully .",200,data)

@note.route('/<int:id>',methods=["DELETE"])
def delete_note(id):
  '''Function to delete the note from database of server by depends on its id'''
  res=delete_row(id)
  if isinstance(res,str):
    return error(res,500,[])
  return response(f"The note with id = {id} is deleted successfully .")
