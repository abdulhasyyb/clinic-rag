import pytest

from clinic.errors import Forbidden, NotFound
from clinic.models import User
from clinic.service import NoteService

DOCTOR_A = User(1, 1, "doctor")
NURSE_A = User(2, 1, "nurse")
BILLING_A = User(3, 1, "billing")
DOCTOR_B = User(4, 2, "doctor")

@pytest.fixture
def service():
    return NoteService()

@pytest.fixture
def note(service):
    return service.add_note(DOCTOR_A, 7, "flu, rest")

def test_reads_own_clinic(service, note):
    assert service.get_note(NURSE_A, note.id) == note

def test_other_clinic_not_found(service, note):
    with pytest.raises(NotFound):
        service.get_note(DOCTOR_B, note.id)
    assert service.audit[-1]["allowed"] is False

def test_billing_cannot_read(service, note):
    with pytest.raises(Forbidden):
        service.get_note(BILLING_A, note.id)
    assert service.audit[-1]["allowed"] is False

def test_billing_cannot_write(service):
    with pytest.raises(Forbidden):
        service.add_note(BILLING_A, 7, "x")

@pytest.mark.parametrize("body", ["", "   "])
def test_blank_body_rejected(service, body):
    with pytest.raises(ValueError):
        service.add_note(DOCTOR_A, 7, body)

def test_list_only_own_clinic(service, note):
    service.add_note(DOCTOR_B, 9, "other")
    assert service.list_notes(NURSE_A) == [note]

def test_nurse_cannot_delete(service, note):
    with pytest.raises(Forbidden):
        service.delete_note(NURSE_A, note.id)

def test_other_clinic_cannot_delete(service, note):
    with pytest.raises(NotFound):
        service.delete_note(DOCTOR_B, note.id)
    assert service.get_note(DOCTOR_A, note.id)

def test_doctor_can_delete(service, note):
    service.delete_note(DOCTOR_A, note.id)
    with pytest.raises(NotFound):
        service.get_note(DOCTOR_A, note.id)

def test_audit_has_no_note_text(service, note):
    service.get_note(DOCTOR_A, note.id)
    assert "flu" not in str(service.audit)
