from fastapi import FastAPI
from database import get_db_connection
from schemas import NoteCreate, NoteUpdate
from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.post("/notes")
def create_note(note: NoteCreate):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO notes (title, content) VALUES (%s, %s) RETURNING id;",
    (note.title, note.content)

)
    new_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return {"status": "success", "message": "Заметка создана", "id": new_id}

@app.get("/notes")
def get_notes():
    conn = get_db_connection()
    cur = conn.cursor()
    
    cur.execute(
        "SELECT * FROM notes;"
    )
    rows = cur.fetchall()
    conn.commit()
    cur.close()
    conn.close()

    result = []
    for row in rows:
        result.append({"id": row[0],"title": row[1],"content": row[2],"created_at": str(row[3])})

    return result    

@app.put("/notes/{note_id}")
def update_note(note_id: int, note: NoteUpdate):
    conn = get_db_connection()
    cur = conn.cursor()
        
    cur.execute("UPDATE notes SET title = %s, content = %s WHERE id = %s;",
    (note.title, note.content, note_id)
    )
    
    if cur.rowcount == 0:
        cur.close()
        conn.close()
        raise HTTPException(status_code=404, detail="Заметка не найдена")
    
    conn.commit()
    cur.close()
    conn.close()

    return {"status": "success", "message": "Заметка обновлена"}

@app.delete("/notes/{note_id}")
def delete_note(note_id: int):

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM notes WHERE id = %s;",
        (note_id,)
    )
    if cur.rowcount == 0:
        cur.close()
        conn.close()
        raise HTTPException(status_code=404, detail="Заметка не найдена")

    conn.commit()
    cur.close()
    conn.close()
    
    return {"status": "success", "message": "Заметка удалена"}


@app.get("/notes/{note_id}")
def get_note(note_id: int):
    conn = get_db_connection()
    cur = conn.cursor()
    
    cur.execute("SELECT * FROM notes WHERE id = %s;", (note_id,))
    row = cur.fetchone()

    conn.commit()
    cur.close()
    conn.close()

    if cur.rowcount == 0:
        cur.close()
        conn.close()
        raise HTTPException(status_code=404, detail="Заметка не найдена")
    else:
        return {
        "id": row[0],
        "title": row[1],
        "content": row[2],
        "created_at": str(row[3])
    }
    