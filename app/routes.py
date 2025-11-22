from flask import Blueprint ,request
from .utils import *
from .database import *

"""
This is code to build APIs within flask , to apply (CURD) on notes.
"""
note=Blueprint("note",__name__,url_prefix="/note")

@note.route("/",methods=["GET"])
def get_notes():
  '''Function to get all the notes in database of server.'''
  data_note= return_all()
  if not data_note:
    return response("There no note in oure system yet.")
  return response("All notes in our system .",200,data_note)

@note.route("/<int:id>",methods=["GET"])
def get_by_id(id):
  '''Function to get note depends on its id .'''
  data_note=return_by_id(id)
  if not data_note:
    return error("This id is not in our system try agein .",404)
  return response(f"This is the note with the {id}",200,data_note)

@note.route("/",methods=["POST"])
def put():
    '''Function to add note to the database of server.'''
    new_data= request.get_json()
    if "title" in new_data.keys() and "content" in new_data.keys() :
      if new_data['title'] and new_data["content"]:
        if not check_title(new_data['title']):
          new_note =add_row(new_data)
          return response("The note add successfully .",201,new_note )
        else:
          return error("The title not is already exists.",400)
      else:
        return error("The title or content of note is empty rewrite it and try agien .",400)
    else:
      return error("Invalid syntax .",400,{ "right syntax " : {"title":"your note title.","content":"your note content."}})

@note.route("/<int:id>",methods=["PUT"])
def update_note(id):
  '''Function to update note in database of server depends on its id .'''
  new_data=request.get_json()
  if new_data:
    if "title" in new_data.keys() and "content" in new_data.keys() :
      if new_data['title'] and new_data['content']:
        if check_title(new_data["title"]):
          return error("This title is already in the system sorry .",400)
        data=update_rows(id,new_data)
        return response(f"The not with id {id} is updated successfully .",200,data)
      else:
        return error("The title or content of note is empty rewrite it and try agien .",400)
    else:
      return error( " Invalid syntax .",400,{ "right syntax" : {"title":"your note title.","content":"your note content."}})
  else :
    return error("This id is not in our system tru agien.",404)

@note.route('/<int:id>',methods=["DELETE"])
def delete_note(id):
  '''Function to delete the note from database of server by depends on its id'''
  delete_row(id)
  return response(f"The note with id = {id} is deleted successfully .")
