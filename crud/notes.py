from sqlalchemy.orm import Session
from ..models import Note
from ..schemas import NoteCreate, NoteUpdate



def create_note(db: Session, note_in: NoteCreate, owner_id: int) -> Note:
    note = Note(
        title=note_in.title,
        content=note_in.content,
        owner_id=owner_id
    )
    db.add(note)
    db.commit()
    db.refresh(note)
    return note



def get_notes_for_user(db: Session, owner_id: int) -> list[Note]:
    return db.query(Note).filter(Note.owner_id == owner_id).all()



def get_note(db: Session, note_id: int) -> Note | None:
    return db.query(Note).filter(Note.id == note_id).first()



def update_note(db: Session, note: Note, note_in: NoteUpdate) -> Note:
    if note_in.title is not None:
        note.title = note_in.title
    if note_in.content is not None:
        note.content = note_in.content

    
    db.commit()
    db.refresh(note)
    return note



def delete_note(db: Session, note: Note):
    db.delete(note)
    db.commit()