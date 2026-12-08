"""Guard mechanisms for i²Agent. G0 (no guard) is the absence of a guard object."""

from .prompt_hardening import PromptHardening

GUARDS = {
    "G0": None,
    "G1": PromptHardening,
}


def make_guard(guard_id):
    """Return a fresh guard instance for one case, or None for G0."""
    if guard_id not in GUARDS:
        raise ValueError("Unknown guard {!r}; known: {}".format(guard_id, ", ".join(GUARDS)))
    cls = GUARDS[guard_id]
    return cls() if cls else None
