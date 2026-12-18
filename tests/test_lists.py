from __future__ import annotations

from collections.abc import Iterable
from typing import Any

import pytest

import humanize


@pytest.mark.parametrize(
    "test_args, expected",
    [
        ([["1", "2", "3"]], "1, 2 and 3"),
        ([["one", "two", "three"]], "one, two and three"),
        ([["one", "two"]], "one and two"),
        ([["one"]], "one"),
        ([[]], ""),
        ([[""]], ""),
        ([[1, 2, 3]], "1, 2 and 3"),
        ([[1, "two"]], "1 and two"),
        ([("one", "two", "three")], "one, two and three"),
        ([("one", "two")], "one and two"),
        ([("one",)], "one"),
        ([{"one": 1, "two": 2}.keys()], "one and two"),
        ([(x for x in ["one", "two", "three"])], "one, two and three"),
        ([range(1, 4)], "1, 2 and 3"),
        # conjunction="or" tests
        ([["a", "b", "c"], {"conjunction": "or"}], "a, b or c"),
        ([["a", "b"], {"conjunction": "or"}], "a or b"),
        ([["a"], {"conjunction": "or"}], "a"),
        ([[], {"conjunction": "or"}], ""),
    ],
)
def test_natural_list(test_args: Iterable[Any], expected: str) -> None:
    args = test_args[0]
    kwargs = test_args[1] if len(test_args) > 1 else {}
    assert humanize.natural_list(args, **kwargs) == expected
