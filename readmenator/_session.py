"""Build session: compute every shared intermediate result once per run.

A rebuild feeds the same scan to a dozen generators. Before this module
each generator that could also run standalone rescanned, re-resolved, and
re-analysed the project. A session keeps those results alive for exactly
one run: code asks for a result by name and by the objects it was derived
from, and the first caller pays for it.

Results are keyed by the identity of their inputs and the session holds a
strong reference to every input, so a key can never be reused by another
object while the session is open. Outside a session nothing is cached.
"""

from __future__ import annotations

from contextlib import contextmanager
from contextvars import ContextVar
from pathlib import Path
from typing import Callable, Dict, Hashable, Iterator, List, Optional, Set, Tuple, TypeVar

T = TypeVar("T")

_SCALARS = (str, int, float, bool, bytes, type(None))
_CONTAINERS = (list, dict, tuple, set, frozenset)


def _key_of(value: object) -> Hashable:
    """Return the key component of one input.

    Scalars compare by value and empty containers by type (callers often
    pass a fresh empty list); everything else compares by identity.

    Args:
        value: Input object of a shared computation.

    Returns:
        Hashable key component.
    """
    if isinstance(value, _SCALARS):
        return type(value).__name__, value
    if isinstance(value, _CONTAINERS) and not value:
        return "empty", type(value).__name__
    return "id", id(value)


class BuildSession:
    """Results shared by the generators of one run over one project root."""

    def __init__(self, root: Path) -> None:
        """Open an empty session.

        Args:
            root: Resolved project root the session belongs to.
        """
        self.root = root
        self._results: Dict[Tuple[Hashable, ...], object] = {}
        self._inputs: List[Tuple[object, ...]] = []
        self._done: Set[str] = set()

    def recall(self, name: str, inputs: Tuple[object, ...], build: Callable[[], T]) -> T:
        """Return the result for *name* and *inputs*, building it on first use.

        Args:
            name: Result name.
            inputs: Every object the result depends on.
            build: Computes the result; an exception is not cached.

        Returns:
            The shared result. Callers must treat it as read-only.
        """
        key = (name,) + tuple(_key_of(item) for item in inputs)
        if key not in self._results:
            self._results[key] = build()
            self._inputs.append(inputs)
        return self._results[key]  # type: ignore[return-value]

    def mark(self, step: str) -> None:
        """Record that an output step finished in this session.

        Args:
            step: Step identifier, usually an output path.
        """
        self._done.add(step)

    def is_done(self, step: str) -> bool:
        """Return whether *step* already finished in this session.

        Args:
            step: Step identifier used with mark().

        Returns:
            True when the step's output is already current.
        """
        return step in self._done


_ACTIVE: ContextVar[Optional[BuildSession]] = ContextVar("readmenator_build_session", default=None)


def current_session() -> Optional[BuildSession]:
    """Return the open build session, or None outside a run."""
    return _ACTIVE.get()


@contextmanager
def build_session(root: Path) -> Iterator[BuildSession]:
    """Open a session for *root*, or join the one already open for it.

    Args:
        root: Project root directory.

    Yields:
        The active session; its results are dropped when the outermost
        context for the root closes.
    """
    resolved = Path(root).resolve()
    active = _ACTIVE.get()
    if active is not None and active.root == resolved:
        yield active
        return
    token = _ACTIVE.set(BuildSession(resolved))
    try:
        session = _ACTIVE.get()
        assert session is not None
        yield session
    finally:
        _ACTIVE.reset(token)


def shared(name: str, inputs: Tuple[object, ...], build: Callable[[], T]) -> T:
    """Compute a result once per open session, or directly without one.

    Args:
        name: Result name.
        inputs: Every object the result depends on.
        build: Computes the result.

    Returns:
        The (possibly shared) result; treat it as read-only.
    """
    session = _ACTIVE.get()
    return build() if session is None else session.recall(name, inputs, build)
