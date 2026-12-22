"""
    Process batches for computation in GPU.
"""

# Import to do annotations.
from tifffile import TiffFile

# Import to compute.
import numpy as np


def assign_batches(tiff_file_object: TiffFile, batch_size_int: int):
    """
        Given a TIFF file, separate it into batches.

        Arguments:
            tiff_file_object (TiffFile).
                The object of TiffFile.
            batch_size_int (int).
                The integer denoting the size of a batch.
    """

    # Get the shape of frames.
    first_frame_shape_int_1d_tuple = tiff_file_object.pages[0].shape

    # If the shape of the frame is not 2:
    if len(first_frame_shape_int_1d_tuple) != 2:

        # Raise a ValueError to print the real shape.
        raise ValueError(f"Expected a grayscale page with shape 2, got {first_frame_shape_int_1d_tuple}")

    # Bound temporary buffers by pixel count, even for very large pages.
    updated_batch_size = min(batch_size_int, max(1, 4_000_000 // np.prod(first_frame_shape_int_1d_tuple)))

    # Iterate each index of each start frame in each batch:
    for index_of_start_frame_in_batch_int in range(0, len(tiff_file_object.pages), updated_batch_size):

        # Initialize an empty list to store frames in the current batch.
        frames_in_batch_float_2d_array_1d_list = []

        # Iterate each index of each frame in the current batch:
        for frame_index_int in range(index_of_start_frame_in_batch_int, min(index_of_start_frame_in_batch_int + updated_batch_size, len(tiff_file_object.pages))):
            
            # Get the current page.
            tiff_page_object = tiff_file_object.pages[frame_index_int]
            
            # If the current page has a different shape or type from the first one's:
            if tiff_page_object.shape != first_frame_shape_int_1d_tuple or tiff_page_object.dtype != tiff_file_object.pages[0].dtype:

                # Raise a ValueError to print the current page has an invalid shape or type.
                raise ValueError(f"Page {frame_index_int} has a different shape or pixel type")
            
            # Convert the current page into an array. Append it into the list.
            frames_in_batch_float_2d_array_1d_list.append(tiff_page_object.asarray())
        
        # Stack the current batch as a 3-dimensional array. Yield it.
        yield index_of_start_frame_in_batch_int, np.stack(frames_in_batch_float_2d_array_1d_list)
