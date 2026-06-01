"""Device detection and management for ML models."""

import torch


def get_device():
    """Detect available device and return device configuration."""
    device_config = {
        "cuda_available": torch.cuda.is_available(),
        "device_name": torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU",
        "device_count": torch.cuda.device_count() if torch.cuda.is_available() else 0,
    }
    return device_config


def should_use_cuda(use_cuda_setting: str) -> bool:
    """Determine if CUDA should be used based on setting and availability."""
    if use_cuda_setting.lower() == "auto":
        return torch.cuda.is_available()
    elif use_cuda_setting.lower() in ("true", "1", "yes"):
        if not torch.cuda.is_available():
            print("CUDA requested but not available. Falling back to CPU.")
            return False
        return True
    return False
