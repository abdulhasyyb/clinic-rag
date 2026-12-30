def mask_email(email:str) -> str:
	"""ali@x.com ->a***@x.com
	ValueError if the is no @"""
	raise NotImplementedError


def count_denied(events: list) -> dict:
	"""{user_id: number of denied events}"""
	raise NotImplementedError


def over_limit(counts: dict, limit: int) -> list:
	"""sorted ids with count > limit"""
	raise NotImplementedError


def can(role: str, action: str) -> bool:
	"""doctor: read. create, delete
	nurse:read,  create
	anything else: False"""
	raise NotImplementedError


def parse_log(line: str) -> dict:
	"""'u42 read p17 deny' ->
	{"user": "u42", "action": "read",
	 "patient": "p17", "allowed": False}
	ValueError if malformed"""
	raise NotImplementedError

