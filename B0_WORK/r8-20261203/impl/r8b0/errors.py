"""Typed, stable error tokens for the Generic PLP product."""
from __future__ import annotations


class PlpError(Exception):
    """An expected product failure with a stable machine-readable token."""

    def __init__(self, token: str, detail: str = ""):
        super().__init__(f"{token}:{detail}" if detail else token)
        self.token = token
        self.detail = detail

    def as_dict(self) -> dict:
        return {"ok": False, "token": self.token, "detail": self.detail}


def fail(token: str, detail: str = "") -> None:
    raise PlpError(token, detail)
