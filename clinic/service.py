from datetime import datetime, timezone

from clinic.errors import Forbidden, NotFound
from clinic.models import Note, User
from clinic.policy import can


class NoteService:
    def __init__(self):
        self._notes = {}
        self._next_id = 1
        self.audit = []

    def _log(self, user, action, note_id, allowed):
        # ids only, never the note text
        self.audit.append({
            "time": datetime.now(timezone.utc),
            "user_id": user.id,
            "tenant_id": user.tenant_id,
            "action": action,
            "note_id": note_id,
            "allowed": allowed,
        })

    def _require(self, user, action, note_id=None):
        # role check
        if not can(user.role, action):
            self._log(user, action, note_id, False)
            raise Forbidden()

    def _find(self, user, action, note_id):
        # clinic (tenant) check
        note = self._notes.get(note_id)
        if (note is None
                or note.tenant_id != user.tenant_id):
            self._log(user, action, note_id, False)
            raise NotFound()
        return note

    def add_note(self, user: User,
                 patient_id: int, body: str) -> Note:
        self._require(user, "create")
        if not body.strip():
            raise ValueError("note is blank")
        note = Note(
            id=self._next_id,
            tenant_id=user.tenant_id,  # never input
            patient_id=patient_id,
            body=body,
        )
        self._notes[note.id] = note
        self._next_id += 1
        self._log(user, "create", note.id, True)
        return note

    def get_note(self, user: User,
                 note_id: int) -> Note:
        note = self._find(user, "read", note_id)
        self._require(user, "read", note_id)
        self._log(user, "read", note_id, True)
        return note

    def list_notes(self, user: User) -> list:
        self._require(user, "read")
        self._log(user, "read", None, True)
        return [n for n in self._notes.values()
                if n.tenant_id == user.tenant_id]

    def delete_note(self, user: User,
                    note_id: int) -> None:
        self._find(user, "delete", note_id)
        self._require(user, "delete", note_id)
        del self._notes[note_id]
        self._log(user, "delete", note_id, True)
