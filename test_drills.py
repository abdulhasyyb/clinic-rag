import pytest

from drills import can, count_denied, mask_email, over_limit, parse_log


def test_mask_email():
    assert mask_email("ali@x.com") == "a***@x.com"
    with pytest.raises(ValueError):
        mask_email("ali.x.com")

def test_count_denied():
    events = [{"user_id": 1, "allowed": False},
              {"user_id": 1, "allowed": True},
              {"user_id": 2, "allowed": False},
              {"user_id": 1, "allowed": False}]
    assert count_denied(events) == {1: 2, 2: 1}

def test_over_limit():
    assert over_limit({3: 9, 1: 5, 2: 1}, 4) == [1, 3]

def test_can():
    assert can("doctor", "delete")
    assert not can("nurse", "delete")
    assert not can("intern", "read")

def test_parse_log():
    assert parse_log("u42 read p17 deny") == {
	"user": "u42", "action": "read", 
	"patient": "p17", "allowed": False}
    for bad in ["u42 read p17",
                "u42 read p17 maybe"]:
        with pytest.raises(ValueError):
            parse_log(bad)
