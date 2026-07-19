from visionforge.utils.seed import seed_everything

import random
import numpy as np
import torch


seed_everything(42)

print("Python :", random.random())
print("NumPy  :", np.random.rand())
print("Torch  :", torch.rand(1))