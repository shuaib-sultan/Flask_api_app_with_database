import mysql.connector
from .passowrod import pass_DB
"""
This is the code for database and SQL query .
"""
def connect_DB():
  '''Function to connect the database of local sever.'''
  db= mysql.connector.connect(
                            host="localhost",
                            user="root",
                            password= pass_DB,
                            database="notes"
  )
  return db
def to_json(cursor):
  '''To convert the result of select query to json data for good request .'''
  rows=cursor.fetchall()
  columns=[col[0] for col in cursor.description]
  result=[]
  for row in rows :
    result.append(dict(zip(columns,row)))
  return result

def return_all():
  '''Function to get all row from the database .'''
  db=connect_DB()
  cursor=db.cursor()
  cursor.execute('select * from note ;')
  js_data=to_json(cursor)
  cursor.close()
  db.close()
  return js_data

def return_by_id(id):
  '''Function to get the one row by id column.'''
  db=connect_DB()
  cursor=db.cursor()
  cursor.execute('select * from note where id = %s ;',(id,))
  js_data=to_json(cursor)
  cursor.close()
  db.close()
  return js_data

def update_rows(id,data):
  '''Funtcion to update row depends on id column'''
  db=connect_DB()
  cursor=db.cursor()
  cursor.execute("update note set title = %s , content = %s  where id = %s ;",(data["title"],data["content"],id))
  db.commit()
  cursor.execute("select * from note where id = %s ;",(id,))
  js_data=to_json(cursor)
  cursor.close()
  db.close()
  return js_data

def delete_row(id):
  '''Function to delete row depends on id column'''
  db=connect_DB()
  cursor=db.cursor()
  cursor.execute("delete from note where id = %s ;",(id,))
  db.commit()
  cursor.close()
  db.close()

def check_title(title):
  db=connect_DB()
  cursor=db.cursor()
  cursor.execute("select id from note where title = %s ;",(title,))
  title_id=cursor.fetchall()
  cursor.close()
  db.close()
  return title_id

def add_row(data):
  db=connect_DB()
  cursor=db.cursor()
  cursor.execute("insert into note(title,content) values(%s,%s) ;",(data['title'],data['content']))
  db.commit()
  cursor.execute("select * from note order by id desc limit 1 ;")
  js_data=to_json(cursor)
  cursor.close()
  db.close()
  return js_data
