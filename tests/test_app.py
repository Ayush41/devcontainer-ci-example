import os

import pytest

from src.app import greet, slugify


def test_greet():
    assert greet("Raj") == "Hello, Raj!"


def test_greet_rejects_empty_name():
    with pytest.raises(ValueError):
        greet("   ")


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Hello World", "hello-world"),
        ("  Dev Containers in CI!  ", "dev-containers-in-ci"),
        ("already-a-slug", "already-a-slug"),
    ],
)
def test_slugify(text, expected):
    assert slugify(text) == expected


def test_runs_inside_the_dev_container():
    """Fails if the tests run on the bare CI runner instead of in the dev container."""
    assert os.environ.get("IN_DEVCONTAINER") == "true"
