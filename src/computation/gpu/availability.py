"""
    Check availability of GPU, and determine if we need to run CPU or GPU to compute.
"""

# Import to do annotations.
from types import ModuleType

# Import to compute.
import numpy as np


def check_availability_of_gpu(device_str: str) -> ModuleType:
    """
         Given a device,
         check availability of GPU if needed,
         and determine if we need to run CPU or GPU to compute.

         Arguments:
             device_str (str).
                The string denoting the device to run.
                If it is "cpu", then return NumPy to compute.
                If it is "gpu". then return CuPy to compute.

        Returns:
            (ModuleType).
                The object of ModuleType to compute.
    """

    # If the argument explicitly requires that computation is based on CPU:
    if device_str == "cpu":

        # Return numpy to compute.
        return np

    # If the argument is not CPU or GPU:
    elif device_str != "gpu":

        # Raise a ValueError to print the correct device choices.
        raise ValueError("The device should be either cpu or gpu")

    # If the argument explicitly requires that computation is based on GPU:
    else:

        # Try to compute using GPU.
        try:

            # Import CuPy to compute using GPU.
            import cupy as cp

            # Create a 1-dimensional CuPy array containing one zero in GPU memory.
            # Compute the sum of the array using CuPy.
            # Convert the single-element result into a native Python scalar.
            cp.zeros(1).sum().item()

            # If the computation using GPU works, then return CuPy to compute.
            return cp

        # If there is any error:
        except Exception as exception_object:

            # Raise a RuntimeError to print that GPU is unavailable.
            raise RuntimeError("GPU is unavailable") from exception_object
