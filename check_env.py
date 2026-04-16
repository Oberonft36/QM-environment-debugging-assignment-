import os
import sys

import cv2
import matplotlib
import numpy
import pandas
import torch
import torchvision

cuda_available = torch.cuda.is_available()
if cuda_available:
    device = torch.cuda.get_device_name(0)
else:
    device = "CPU only"

a = sys.version.split()[0]
b = os.environ.get("CONDA_DEFAULT_ENV", "unknown")

print(f"Python version: {a}")
print(f"Conda environment: {b}")
print(f"PyTorch version: {torch.__version__}")
print(f"torchvision version: {torchvision.__version__}")
print(f"CUDA available: {cuda_available}")
print(f"Device: {device}")