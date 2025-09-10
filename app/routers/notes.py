# app/routers/notes.py
from typing import List

from app import schemas
from app.core.auth_handler import auth_handler
from app.crud import note as crud_note
from app.db.session import get_db
from app.models.note import Note
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

router = APIRouter(prefix="/notes", tags=["notes"])


@router.post("/", response_model=schemas.NoteOut, status_code=201)
def create_note(
    note_in: schemas.NoteCreate,
    db: Session = Depends(get_db),
    current_user=Depends(auth_handler.get_current_user),
):
    # current_user is a models.User instance
    return crud_note.create_note_with_owner(db, note_in, owner_id=current_user.id)  # type: ignore


@router.get("/", response_model=List[schemas.NoteOut])
def list_notes(
    page: int = Query(1, ge=1),
    per_page: int = Query(10, ge=1, le=100),
    search: str | None = None,
    db: Session = Depends(get_db),
):
    skip = (page - 1) * per_page
    if search:
        return crud_note.search_notes(db, search, skip=skip, limit=per_page)
    return crud_note.get_notes(db, skip=skip, limit=per_page)


@router.get("/{note_id}", response_model=schemas.NoteOut)
def get_note(
    note_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(auth_handler.get_current_user),
):
    note = db.get(Note, note_id)
    if not note:
        raise HTTPException(status_code=404, detail="note not found")
    if note.user_id != current_user.id:
        # only owner should access
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this note",
        )
    return note


@router.put("/{note_id}", response_model=schemas.NoteOut)
def update_note(
    note_id: int,
    note_in: schemas.NoteCreate,
    db: Session = Depends(get_db),
    current_user=Depends(auth_handler.get_current_user),
):
    note = db.get(Note, note_id)
    if not note:
        raise HTTPException(status_code=404, detail="note not found")
    if note.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to edit this note",
        )
    # modify fields
    note.title = note_in.title
    note.content = note_in.content
    db.commit()
    db.refresh(note)
    return note


@router.delete("/{note_id}", status_code=204)
def delete_note(
    note_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(auth_handler.get_current_user),
):
    note = db.get(Note, note_id)
    if not note:
        raise HTTPException(status_code=404, detail="note not found")
    if note.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this note",
        )
    db.delete(note)
    db.commit()
    return None


@router.get("/me", response_model=List[schemas.NoteOut])
def get_my_notes(
    page: int = Query(1, ge=1),
    per_page: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user=Depends(auth_handler.get_current_user),
):
    skip = (page - 1) * per_page
    return crud_note.get_notes_by_user(db, current_user.id, skip=skip, limit=per_page)
"""

1. Official Streamlit Documentation Go through Once all pages
1. State management in Streamlit vs normal frontend apps like React, Flutter
1. 
"""