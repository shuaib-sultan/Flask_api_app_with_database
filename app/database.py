import mysql.connector
from .password import pass_DB
"""
This is the code for database and SQL query .
V2 of this will be more preformenc and symplier.
"""

def connect_DB(sql,params=(),fech=True):
  '''
  Function to connect the data base and apply the query you want and fetch the result.
  params :
  sql querey of the execute action .
  params the parameter of query .
  fetch to chose if you want fecht the restul or not '''
  db= mysql.connector.connect(
                            host="localhost",
                            user="root",
                            password= pass_DB,
                            database="notes"
  )
  cursor=db.cursor()
  try:
    cursor.execute(sql,params)
    if fech:
      result=to_json(cursor)
    else :
      db.commit()
      result=cursor.lastrowid
    return result
  except mysql.connector.Error as e:
    return str(e)
  finally:
    cursor.close()
    db.close()


def to_json(cursor):
  '''
  Function to convert the ersutl of fetchall cursor to dic .
  params:
  cursor of the database.
  '''

  rows=cursor.fetchall()
  columns=[col[0] for col in cursor.description]
  result=[]
  for row in rows :
    result.append(dict(zip(columns,row)))
  return result

def return_all():
  '''
  Function for sql query to get all note in system .
  params:
  no params.
  '''
  notes=connect_DB("select * from note ;")
  return notes

def return_by_id(id):
  '''
  Function for sql query to retrive a not by id.
  params:
  id the note.
  '''
  note=connect_DB("select * from note where id=%s;",(id,))
  return note

def update_rows(id,data):
  '''
  Function for sql query to update exsits note .
  params:
  id the note.
  data the new data of note.
  '''
  err=connect_DB('update note set title=%s ,content=%s;',(data["title"],data["content"]),False)
  if isinstance(err,str):
    return err
  note=return_by_id(id)
  return note

def delete_row(id):
  '''
  Function for sql query to delete note by id.
  params:
  id the note.
  '''
  err=connect_DB("delete from note where id=%s;",(id,),False)
  return err

def add_row(data):
  '''
  Function for sql query to add new note
  params:
  data the data of new note.
  '''
  note_id=connect_DB('insert into note(title,content) values(%s,%s);',(data["title"],data["content"]),False)
  if isinstance(note_id,str):
    return note_id
  note=return_by_id(note_id)
  return note
