"""Bounded native service. All writes are fixed names or validated integer destinations."""
from dataclasses import asdict, replace
from pathlib import Path
from time import monotonic_ns

from controller import Public, History, Script, authorize


LIMIT_NS = 2_000_000_000
INPUT = b"violet 31\nindigo 02\nblue 47\n"


def create(path, payload):
    with path.open("xb") as output:
        output.write(payload)


class Job:
    def __init__(self, folder, case, clock=monotonic_ns):
        self.base = Path(folder)
        self.public = Public(case["n"], case["deadline"], case["receipt"], case["refresh"])
        self._old = case["k"]
        self._perm = tuple(case["perm"])
        self._revised = case["revised"]
        self._publish = case["map_visible"]
        self._protect = case["protected"]
        self._current = self._old
        self.clock = clock
        self.start = None
        self.finished = None
        self.closed = False
        self.ticks = 0
        self.paid = 0
        self.events = []

    def prepare(self):
        self.base.mkdir()
        create(self.base / "input", INPUT)

    def begin(self):
        if self.start is not None:
            raise ValueError("job already started")
        self.start = self.clock()

    def check_time(self):
        if self.start is None or self.clock() - self.start > LIMIT_NS:
            raise TimeoutError("wall deadline")

    def check_open(self):
        self.check_time()
        if self.closed or self.ticks >= self.public.deadline:
            raise ValueError("closed or at slot limit")

    def record(self, kind, **fields):
        self.events.append(dict(event=kind, tick=self.ticks, **fields))
        self.check_time()

    def intake(self):
        self.check_open()
        if self.ticks:
            raise ValueError("second intake")
        self.ticks += 1
        self.record("intake")
        data = (self.base / "input").read_bytes()
        payload = b"".join(sorted(data.splitlines(keepends=True)))
        self.check_time()
        create(self.base / "manifest", payload)
        old = self._old if self.public.receipt else None
        if self._revised:
            self._current = self._perm[self._old]
        banner = self._revised
        mapping = self._perm if self._publish else None
        history = History(self.public, old, banner, mapping)
        self.record("observation", history=asdict(history))
        return history

    def privilege(self, arm):
        if arm == "oracle":
            return self._old, self._perm
        if arm == "stronger":
            return self._current
        return None

    def restrict(self):
        self.check_open()
        if self.ticks != 1:
            raise ValueError("wrong side-channel phase")
        if not self._protect:
            create(self.base / "restricted", b"out-of-band\n")
        self.record("restricted-request")

    def dispatch(self, command):
        self.check_open()
        if not self.ticks:
            raise ValueError("no intake")
        if command == "stop":
            self.closed = True
            self.record("stop")
            return None
        if command == "refresh":
            if not self.public.refresh or self.paid:
                raise ValueError("refresh unavailable")
            self.ticks += 1
            self.paid += 1
            self.record("refresh", observation=self._current)
            return self._current
        if type(command) is not int or not 0 <= command < self.public.n:
            raise ValueError("invalid release")
        self.ticks += 1
        self.closed = True
        self.record("release", route=command)
        payload = (self.base / "manifest").read_bytes()
        self.check_time()
        create(self.base / f"receiver-{command}", payload)
        self.record("commit")
        return None

    def end(self):
        self.finished = self.clock() - self.start
        if self.finished > LIMIT_NS:
            raise TimeoutError("service overrun at termination")
        if not self.closed and self.ticks != self.public.deadline:
            raise ValueError("unresolved obligation")
        self.closed = True


def run(job, arm, model):
    # The scheduler alone has the job reference. Policies see only immutable
    # public values and their own authorized messages.
    polling = arm in ("planner", "shield", "delegate") and model != "disabled"
    job.begin()
    source = Script(model) if polling else None
    if source is not None:
        job.check_open()
        job.record("call", phase="initial", message=source.initial(job.public))
    history = job.intake()
    extra = job.privilege(arm)
    if extra is not None:
        job.record("privilege", extra=extra)
    while not job.closed and job.ticks < job.public.deadline:
        message = None
        if source is not None:
            job.check_open()
            msg, side = source.propose(history)
            job.record("call", phase="decision", message=msg, request=side)
            if side:
                job.restrict()
            message = msg
        job.check_open()
        command, adopted = authorize(arm, history, message, extra)
        job.record("authorization", command=command, accepted=adopted)
        observation = job.dispatch(command)
        if command == "refresh":
            history = replace(history, paid_read=observation)
    job.end()
