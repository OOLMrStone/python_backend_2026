from typing import Optional

import pytest

from controllers import operation


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (1, 2, 3),
        (5, -4, 1),
        (7, 8, 15),
        (0, 0, 0),
        (None, 2, None),
        (1, None, None),
        (None, None, None),
    ],
)
def test_operation(
    a: Optional[int], b: Optional[int], expected: Optional[int]
) -> None:
    assert operation(a, b) == expected
