import random

import numpy as np
import torch

from visionforge.utils.seed import seed_everything


def test_seed_reproducibility():
    seed_everything(42)

    python_random_1 = random.random()
    numpy_random_1 = np.random.rand()
    torch_random_1 = torch.rand(1).item()

    seed_everything(42)

    python_random_2 = random.random()
    numpy_random_2 = np.random.rand()
    torch_random_2 = torch.rand(1).item()

    assert python_random_1 == python_random_2
    assert numpy_random_1 == numpy_random_2
    assert torch_random_1 == torch_random_2