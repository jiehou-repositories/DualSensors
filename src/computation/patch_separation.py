"""
    Separate frames into patches.
"""

# Import to compute.
import numpy as np


def separate_patches(frames_float_3d_array: np.ndarray, number_of_patches_in_rows_of_a_frame_int: int, number_of_patches_in_columns_of_a_frame_int: int) -> np.ndarray:
    """
        Given a 3-dimensional array containing frames, divide it into patches based on settings from arguments.

        Arguments:
            frames_float_3d_array (np.ndarray).
                The 3-dimensional array containing frames as 2-dimensional arrays.
            number_of_patches_in_rows_of_a_frame_int (int).
                The integer denoting the number of patches in rows of a frame.
            number_of_patches_in_columns_of_a_frame_int (int).
                The integer denoting the number of patches in columns of a frame.
                
        Returns:
            (np.ndarray).
                The 5-dimensional array containing patches.
                    Indices in dimension 0: which frame.
                    Indices in dimension 1: which row patch in that frame.
                    Indices in dimension 2: which column patch in that frame.
                    Indices in dimension 3: which row pixel in that row patch in that frame.
                    Indices in dimension 4: which column pixel in that column patch in that frame.
    """

    # Get sizes of frames.
    number_of_frames_int, frame_number_of_rows_int, frame_number_of_columns_int = frames_float_3d_array.shape

    # If the number of patches in rows or columns in a frame is not in the valid range:
    if not (1 <= number_of_patches_in_rows_of_a_frame_int <= frame_number_of_rows_int and 1 <= number_of_patches_in_columns_of_a_frame_int <= frame_number_of_columns_int):

        # Raise a ValueError to print invalid numbers of patches.
        raise ValueError(f"Patches {number_of_patches_in_rows_of_a_frame_int} x {number_of_patches_in_columns_of_a_frame_int} do not fit {frame_number_of_rows_int} x {frame_number_of_columns_int} frames")

    # If sizes of patches are not all the same:
    if frame_number_of_rows_int % number_of_patches_in_rows_of_a_frame_int != 0 or frame_number_of_columns_int % number_of_patches_in_columns_of_a_frame_int != 0:

        # Raise a ValueError to print that sizes of patches are not all the same.
        raise ValueError(f"Sizes of patches are not all the same.")

    # If sizes of patches are all the same:
    else:

        # Compute numbers of patches in two dimensions.
        patch_number_of_rows_int, patch_number_of_columns_int = frame_number_of_rows_int // number_of_patches_in_rows_of_a_frame_int, frame_number_of_columns_int // number_of_patches_in_columns_of_a_frame_int

        # Reshape frames.
        # Indices in dimension 0: which frame.
        # Indices in dimension 1: which row patch in that frame.
        # Indices in dimension 2: which row pixel in that row patch in that frame.
        # Indices in dimension 3: which column patch in that frame.
        # Indices in dimension 4: which column pixel in that column patch in that frame.
        reshaped_frames_as_patches_float_5d_array = frames_float_3d_array.reshape(number_of_frames_int, number_of_patches_in_rows_of_a_frame_int, patch_number_of_rows_int, number_of_patches_in_columns_of_a_frame_int, patch_number_of_columns_int)

        # Transpose axes of patches.
        # Indices in dimension 0 (0 before): which frame.
        # Indices in dimension 1 (1 before): which row patch in that frame.
        # Indices in dimension 2 (3 before): which column patch in that frame.
        # Indices in dimension 3 (2 before): which row pixel in that row patch in that frame.
        # Indices in dimension 4 (4 before): which column pixel in that column patch in that frame.
        transposed_reshaped_frames_as_patches_float_5d_array = reshaped_frames_as_patches_float_5d_array.transpose(0, 1, 3, 2, 4)

        # Return all patches.
        return transposed_reshaped_frames_as_patches_float_5d_array
