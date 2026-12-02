import os

import pytest

from faker import Generator
from faker.generator import Sentinel
from faker.generator import random as shared_random

pytestmark = pytest.mark.skipif(not hasattr(os, "fork"), reason="needs os.fork")


def draw_in_forked_child():
    read_end, write_end = os.pipe()
    pid = os.fork()
    if pid == 0:
        try:
            os.close(read_end)
            os.write(write_end, str(shared_random.getrandbits(64)).encode())
        finally:
            os._exit(0)
    os.close(write_end)
    os.waitpid(pid, 0)
    with os.fdopen(read_end) as pipe:
        return pipe.read()


@pytest.fixture(autouse=True)
def restore_seed():
    state = shared_random.getstate()
    is_seeded, global_seed = Generator._is_seeded, Generator._global_seed
    yield
    shared_random.setstate(state)
    Generator._is_seeded, Generator._global_seed = is_seeded, global_seed


class TestForkedChildren:
    """A forked child must not replay its parent's sequence by accident"""

    def test_unseeded_children_draw_different_values(self):
        # As at import, before any seed() call; other tests may have seeded.
        Generator._is_seeded, Generator._global_seed = False, Sentinel

        draws = {draw_in_forked_child() for _ in range(3)}

        assert len(draws) == 3

    def test_children_draw_different_values_after_seed_none(self):
        Generator.seed(None)

        draws = {draw_in_forked_child() for _ in range(3)}

        assert len(draws) == 3

    def test_children_keep_an_explicit_seed(self):
        Generator.seed(4321)

        draws = {draw_in_forked_child() for _ in range(3)}

        assert len(draws) == 1
