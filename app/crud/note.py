
import app.schemas as schemas
from app.models.note import Note
from sqlalchemy.orm import Session


def create_note(db: Session, note_in: schemas.NoteCreate):
    db_note = Note(**note_in.dict())
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note

def get_notes(db: Session, skip: int = 0, limit: int = 10):
    return db.query(Note).offset(skip).limit(limit).all()

def search_notes(db: Session, keyword: str, skip: int = 0, limit: int = 10):
    return (
        db.query(Note)
        .filter(Note.title.ilike(f"%{keyword}%"))
        .offset(skip)
        .limit(limit)
        .all()
    )

def update_note(db: Session, note_id: int, note_in: schemas.NoteCreate):
    note = db.query(Note).filter(Note.id == note_id).first()
    if not note:
        return None
    note.title = note_in.title
    note.content = note_in.content
    note.user_id = note_in.user_id  # type: ignore # optional: if you want to reassign ownership
    db.commit()
    db.refresh(note)
    return note


def delete_note(db: Session, note_id: int):
    note = db.query(Note).filter(Note.id == note_id).first()
    if not note:
        return None
    db.delete(note)
    db.commit()
    return note

def get_notes_by_user(db: Session, user_id: int, skip: int = 0, limit: int = 10):
    return (
        db.query(Note)
        .filter(Note.user_id == user_id)
        .offset(skip)
        .limit(limit)
        .all()
    )

def create_note_with_owner(db: Session, note_in: schemas.NoteCreate, owner_id: int):
    db_note = Note(title=note_in.title, content=note_in.content, user_id=owner_id)
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note