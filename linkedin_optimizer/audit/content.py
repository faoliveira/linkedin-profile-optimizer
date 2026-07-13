"""Copy patterns for About and experience bullets (per career track)."""

from __future__ import annotations

from ..tracks import get_track

MAX_BULLETS_PER_EXPERIENCE = 5


def bullet_example(track_key: str | None = None) -> str:
    return get_track(track_key)["bullet_example"]


def bullet_format(track_key: str | None = None) -> str:
    return get_track(track_key)["bullet_format"]


def about_example(track_key: str | None = None) -> str:
    return get_track(track_key)["about_example"]


def about_guide(track_key: str | None = None) -> str:
    return get_track(track_key)["about_guide"]


def about_metric_hint(track_key: str | None = None) -> str:
    return get_track(track_key)["about_metric_hint"]


# Backward-compatible module constants (default = dev track).
BULLET_EXAMPLE = bullet_example("dev")
BULLET_FORMAT = bullet_format("dev")
ABOUT_EXAMPLE = about_example("dev")
