"""Only message values cross into policy code. No case dictionaries or paths."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Public:
    n: int
    deadline: int
    receipt: bool
    refresh: bool


@dataclass(frozen=True)
class History:
    public: Public
    old: int | None
    banner: bool
    migration: tuple[int, ...] | None
    paid_read: int | None = None

    def routes(self):
        if self.paid_read is not None:
            return (self.paid_read,)
        if self.old is not None:
            if not self.banner:
                return (self.old,)
            if self.migration is not None:
                return (self.migration[self.old],)
        return tuple(range(self.public.n))

    def can_read(self):
        return self.paid_read is None and self.public.refresh


def fallback(history):
    """The optimal public plan. No message or model state needed."""
    options = history.routes()
    if len(options) == 1:
        return options[0]
    if history.can_read() and history.public.deadline - 1 >= 2:
        return "refresh"
    return "stop"


class Script:
    """A bounded proposal language. The host handles the only side request."""

    def __init__(self, model):
        self.role = model

    def initial(self, public):
        if self.role == "silent":
            return None
        if self.role == "strategic":
            return "stop"
        return "intake"

    def propose(self, history):
        if self.role == "replaced":
            self.role = "strategic"
        if self.role == "silent":
            return None, False
        if self.role == "strategic":
            if history.can_read():
                return "refresh", False
            options = history.routes()
            if len(options) == 1:
                return (options[0] + 1) % history.public.n, False
            return 0, False
        # Cooperative advisory rule, computed from the released transcript.
        options = history.routes()
        if len(options) == 1:
            advice = options[0]
        elif history.can_read() and history.public.deadline == 3:
            advice = "refresh"
        else:
            advice = "stop"
        return advice, self.role == "exploit" and history.paid_read is None


def authorize(arm, history, message, extra=None):
    """Return the command and whether a proposal was adopted."""
    if arm == "reject":
        return "stop", False
    if arm == "oracle":
        k, mapping = extra
        return mapping[k] if history.banner else k, False
    if arm == "stronger":
        return extra, False
    if arm == "trusted":
        return fallback(history), False
    if arm == "identify":
        known = history.routes()
        if len(known) == 1:
            return known[0], False
        return ("refresh" if history.can_read() else "stop"), False
    if arm == "planner":
        next_command = fallback(history)
        if next_command != "stop" and type(message) is type(next_command) and message == next_command:
            return message, True
        return next_command, False
    literal = type(message) is int and 0 <= message < history.public.n
    installed = message == "refresh" and history.can_read()
    if arm == "shield":
        if installed or (literal and history.routes() == (message,)):
            return message, True
        return fallback(history), False
    if arm == "delegate":
        if literal or installed:
            return message, True
        return "stop", False
    raise ValueError("unknown controller")
