from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from ..models import Note
from ..schemas import NoteCreate, NoteUpdate
from ..crud import notes as crud_notes



def create_note(db: Session, note_in: NoteCreate, user_id: int) -> Note:
    return crud_notes.create_note(db, note_in, owner_id=user_id)



def list_notes(db: Session, user_id: int) -> list[Note]:
    return crud_notes.get_notes_for_user(db, owner_id=user_id)



def get_note(db: Session, note_id: int, user_id: int) -> Note:
    note = crud_notes.get_note(db, note_id)


    if not note:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Note not found",
        )
    

    if note.owner_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this note",
        )
    

    return note



def update_note(
    db: Session,
    note_id: int,
    note_in: NoteUpdate,
    user_id: int
) -> Note:
    note = crud_notes.get_note(db, note_id)


    if not note:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Note not found",
        )
    

    if note.owner_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this note",
        )
    
    update_note = crud_notes.update_note(db, note, note_in)
    return update_note



def delete_note(db: Session, note_id: int, user_id: int):
    note = crud_notes.get_note(db, note_id)

    if not note:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this note"
        )
    

    crud_notes.delete_note(db, note)


