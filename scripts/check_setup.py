"""Verify the software stack without opening a serial port."""
from importlib.metadata import version
from shutil import which
import sys

import lerobot
import scservo_sdk
import torch

print("Python", sys.version.split()[0])
print("LeRobot", version("lerobot"))
print("Feetech SDK", scservo_sdk.__name__)
print("PyTorch", torch.__version__, "MPS available", torch.backends.mps.is_available())
for command in ("lerobot-find-port", "lerobot-setup-motors"):
    if not which(command):
        raise SystemExit(f"Missing command: {command}")
print("Software check passed. No motor commands sent.")
