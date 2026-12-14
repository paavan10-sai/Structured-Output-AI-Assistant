"""JSON parsing and schema validation. Uses only Python standard-library modules."""
import json

ALLOWED_CATEGORIES = {"examinations", "fees", "laboratory", "general"}
REQUIRED_KEYS = {"category", "reply"}

class ValidationError(ValueError):
    """Raised when a response is malformed or violates the response schema."""

def parse_and_validate(raw_response: str) -> dict:
    if not isinstance(raw_response, str) or not raw_response.strip():
        raise ValidationError("Response is empty.")
    try:
        data = json.loads(raw_response)
    except json.JSONDecodeError as exc:
        raise ValidationError(f"Malformed JSON: {exc.msg}") from exc
    if not isinstance(data, dict):
        raise ValidationError("Top-level JSON value must be an object.")
    if set(data.keys()) != REQUIRED_KEYS:
        missing = REQUIRED_KEYS - set(data.keys())
        extra = set(data.keys()) - REQUIRED_KEYS
        raise ValidationError(f"Wrong keys. Missing={sorted(missing)}; extra={sorted(extra)}")
    category = data["category"]
    reply = data["reply"]
    if not isinstance(category, str) or category not in ALLOWED_CATEGORIES:
        raise ValidationError(f"Invalid category: {category!r}")
    if not isinstance(reply, str) or not reply.strip():
        raise ValidationError("Reply must be a non-empty string.")
    return {"category": category, "reply": reply.strip()}
