from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..auth.deps import get_current_user
from ..models import User
from ..schemas import NoteCreate, NoteUpdate, NoteRead
from ..services import notes as note_service



router = APIRouter(
    prefix="/notes",
    tags=["notes"]
)



@router.post("/", response_model=NoteRead)
def create_note(
    note_in: NoteCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    note = note_service.create_note(db, note_in, user_id=current_user.id)
    return note

def list_notes(
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    notes = note_service.list_notes(db, user_id=current_user.id)
    return notes



@router.get("/{note_id}", response_model=NoteRead)
def get_note(
    note_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    note = note_service.get_note(db, note_id, user_id=current_user.id)
    return note



@router.put("/{note_id}", response_model=NoteRead)
def update_note(
    note_id: int,
    note_in: NoteUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    note = note_service.update_note(
        db,
        note_id,
        note_in,
        user_id=current_user.id
    )
    return note



@router.delete("/{note_id}")
def delete_note(
    note_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    note_service.delete_note(db, note_id, user_id=current_user.id)
    return {"detail": "Note deleted"}