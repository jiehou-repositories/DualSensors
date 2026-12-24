"""
    Compute statistics of frames.
"""

# Import to do annotations.
from pandas import DataFrame

# Import to access paths of files.
from pathlib import Path

# Import to compute.
from src.computation import patch_separation

# Import to assign batches.
from src.computation.gpu.batches import assign_batches

# Import to do annotations.
from types import ModuleType

# Import to compute.
import numpy as np

# Import to save data.
import pandas as pd

# Import to access TIFF files.
import tifffile


def load_tiff_and_assign_batches_to_compute_statistics_of_frames(tiff_file_path_object: Path, xp: ModuleType, batch_size_int: int = 64) -> DataFrame:
    """
        Given a Path object of a TIFF file, assign it into batches, and compute statistics for each batch.

        Arguments:
            tiff_file_path_object (Path)
                The Path object of a TIFF file.
            xp (ModuleType).
                The ModuleType denoting either cp or np to compute arrays based on GPU or CPU.
            batch_size_int (int).
                Default value is 64.
                The integer denoting the number of frames in one batch.

        Returns:
             (DataFrame).
                The object of DataFrame containing statistics of all frames.
    """

    # Initialize a list to store statistics for each batch.
    batches_statistics_dataframe_object_1d_list = []

    # Open the TIFF file.
    with tifffile.TiffFile(tiff_file_path_object) as tiff_file_object:

        # Iterate through batches of frames.
        for start_frame_index_int, batch_frames_float_3d_array in assign_batches(tiff_file_object=tiff_file_object, batch_size_int=batch_size_int):

            # Compute statistics of the current batch.
            statistics_dataframe_object = compute_statistics_of_frames(frames_float_3d_array=batch_frames_float_3d_array, start_frame_index_int=start_frame_index_int, xp=xp)

            # Store statistics.
            batches_statistics_dataframe_object_1d_list.append(statistics_dataframe_object)

    # Combine statistics from all batches.
    return pd.concat(batches_statistics_dataframe_object_1d_list, ignore_index=True)


def load_tiff_and_assign_batches_to_compute_statistics_of_patches(tiff_file_path_object: Path, xp: ModuleType, number_of_patches_in_rows_of_a_frame_int: int, number_of_patches_in_columns_of_a_frame_int: int, batch_size_int: int = 64) -> list[list[DataFrame]]:
    """
        Given a Path object of a TIFF file, assign it into batches, separate frames into patches, and compute statistics for each batch.

        Arguments:
            tiff_file_path_object (Path)
                The Path object of a TIFF file.
            xp (ModuleType).
                The ModuleType denoting either cp or np to compute arrays based on GPU or CPU.
            number_of_patches_in_rows_of_a_frame_int (int).
                The integer denoting the number of patches in rows of a frame.
            number_of_patches_in_columns_of_a_frame_int (int).
                The integer denoting the number of patches in columns of a frame.
            batch_size_int (int).
                Default value is 64.
                The integer denoting the number of frames in one batch.

        Returns:
             (list[list[DataFrame]]).
                The 2-dimensional list containing statistics of all patches.
                The statistics of a patch is stored at the corresponding coordinates.
    """

    # Initialize a 2-dimensional list to store statistics of patches as batches.
    batches_statistics_dataframe_object_2d_list = [[[] for _ in range(number_of_patches_in_columns_of_a_frame_int)] for _ in range(number_of_patches_in_rows_of_a_frame_int)]

    # Open the TIFF file.
    with tifffile.TiffFile(tiff_file_path_object) as tiff_file_object:

        # Iterate through batches of frames.
        for start_frame_index_int, batch_frames_float_3d_array in assign_batches(tiff_file_object=tiff_file_object, batch_size_int=batch_size_int):

            # Separate frames in batches into patches in batches.
            batch_transposed_reshaped_frames_as_patches_float_5d_array = patch_separation.separate_patches(frames_float_3d_array=batch_frames_float_3d_array, number_of_patches_in_rows_of_a_frame_int=number_of_patches_in_rows_of_a_frame_int, number_of_patches_in_columns_of_a_frame_int=number_of_patches_in_columns_of_a_frame_int)

            # Get all sizes of patches.
            number_of_frames_int, number_of_patches_in_rows_of_a_frame_int, number_of_patches_in_columns_of_a_frame_int, patch_number_of_rows_int, patch_number_of_columns_int = batch_transposed_reshaped_frames_as_patches_float_5d_array.shape

            # Compress patches into one dimension.
            batch_reshaped_patches_float_3d_array = batch_transposed_reshaped_frames_as_patches_float_5d_array.reshape(-1, batch_transposed_reshaped_frames_as_patches_float_5d_array.shape[3], batch_transposed_reshaped_frames_as_patches_float_5d_array.shape[4])

            # Compute statistics of the current batch.
            batch_patches_statistics_dataframe_object = compute_statistics_of_frames(frames_float_3d_array=batch_reshaped_patches_float_3d_array, start_frame_index_int=start_frame_index_int, xp=xp)

            # Set the frame index for the statistics of each patch. Repeat the same index of a frame for the number of patches in a frame.
            batch_patches_statistics_dataframe_object["indices_of_frames"] = np.repeat(np.arange(start_frame_index_int, start_frame_index_int + number_of_frames_int), number_of_patches_in_rows_of_a_frame_int * number_of_patches_in_columns_of_a_frame_int)

            # Repeat indices of patches for the number of patches in a frame. Separate them into row indices and column indices.
            patches_row_indices_int_1d_array, patches_column_indices_int_1d_array = np.divmod(np.tile(np.arange(number_of_patches_in_rows_of_a_frame_int * number_of_patches_in_columns_of_a_frame_int), number_of_frames_int), number_of_patches_in_columns_of_a_frame_int)

            # Get all indices of row pixels in a patch.
            row_pixels_indices_int_1d_array = np.arange(number_of_patches_in_rows_of_a_frame_int + 1) * patch_number_of_rows_int // number_of_patches_in_rows_of_a_frame_int

            # Get all indices of column pixels in a patch.
            column_pixels_indices_int_1d_array = np.arange(number_of_patches_in_columns_of_a_frame_int + 1) * patch_number_of_columns_int // number_of_patches_in_columns_of_a_frame_int

            # Get locations of patches and pixels for all patches into a dictionary.
            locations_str_and_indices_int_1d_array_dict = pd.DataFrame(
                dict(
                    row_patch_index=patches_row_indices_int_1d_array, column_patch_index=patches_column_indices_int_1d_array,
                    start_row_pixel_index=row_pixels_indices_int_1d_array[patches_row_indices_int_1d_array], end_row_pixel_index=row_pixels_indices_int_1d_array[patches_row_indices_int_1d_array + 1],
                    start_column_pixel_index=column_pixels_indices_int_1d_array[patches_column_indices_int_1d_array], end_column_pixel_index=column_pixels_indices_int_1d_array[patches_column_indices_int_1d_array + 1]
                )
            )

            # Get the complete statistics.
            complete_batch_patches_statistics_dataframe_object = pd.concat([batch_patches_statistics_dataframe_object.iloc[:, :1], locations_str_and_indices_int_1d_array_dict, batch_patches_statistics_dataframe_object.iloc[:, 1:]], axis=1)

            # Iterate through patch rows.
            for patch_row_index_int in range(number_of_patches_in_rows_of_a_frame_int):

                # Iterate through patch columns.
                for patch_column_index_int in range(number_of_patches_in_columns_of_a_frame_int):

                    # Compute the local patch index.
                    patch_index_int = patch_row_index_int * number_of_patches_in_columns_of_a_frame_int + patch_column_index_int

                    # Extract statistics of the same patch across frames. Each step can skip the number of patches in a frame.
                    patch_dataframe_object = complete_batch_patches_statistics_dataframe_object.iloc[patch_index_int::number_of_patches_in_rows_of_a_frame_int * number_of_patches_in_columns_of_a_frame_int].reset_index(drop=True)

                    # Store the DataFrame.
                    batches_statistics_dataframe_object_2d_list[patch_row_index_int][patch_column_index_int].append(patch_dataframe_object)

    # Iterate through patch rows.
    for patch_row_index_int in range(number_of_patches_in_rows_of_a_frame_int):

        # Iterate through patch columns.
        for patch_column_index_int in range(number_of_patches_in_columns_of_a_frame_int):

            # Get all statistics of the current patch.
            patch_dataframe_object_1d_list = batches_statistics_dataframe_object_2d_list[patch_row_index_int][patch_column_index_int]

            # Combine statistics of the current patch from all batches.
            batches_statistics_dataframe_object_2d_list[patch_row_index_int][patch_column_index_int] = pd.concat(patch_dataframe_object_1d_list, ignore_index=True)

    # Return statistics of all patches.
    return batches_statistics_dataframe_object_2d_list


def compute_statistics_of_frames(frames_float_3d_array: np.ndarray, start_frame_index_int: int, xp: ModuleType) -> DataFrame:
    """
        Given an array containing frames,
        compute statistics of them and return a DataFrame with statistics.

        Arguments:
            frames_float_3d_array (np.ndarray).
                The 3-dimensional array containing frames as 2-dimensional arrays.
            start_frame_index_int (int).
                The integer denoting the first frame.
            xp (ModuleType).
                The ModuleType denoting either cp or np to compute arrays based on GPU or CPU.

        Returns:
            (DataFrame).
                The object of DataFrame containing statistics of frames.
    """

    # Get the shape of frames.
    number_of_frames_int, height_int, width_int = frames_float_3d_array.shape

    # If the type of the pixel is not valid or there is no pixel:
    if frames_float_3d_array.dtype.kind not in "uifb" or not height_int * width_int:

        # Raise a ValueError to print.
        raise ValueError("Expected real-valued grayscale frames with pixels")

    # If the type of the pixel is float64, then check if there is any NaN, +inf, -inf in frames:
    if frames_float_3d_array.dtype.kind == "f" and not np.isfinite(frames_float_3d_array).all():

        # Raise a ValueError to print.
        raise ValueError(f"Found NaN or Inf pixels in batch starting at {start_frame_index_int}")

    # Reshape frames to 2-dimensional array. Each frame will become a row.
    frames_float_2d_array = xp.asarray(frames_float_3d_array.reshape(number_of_frames_int, -1), dtype=xp.float64)

    # Compute the mean value for each frame.
    mean_float_1d_array = frames_float_2d_array.mean(axis=1)

    # Store the mean values into a dictionary. This dictionary stores key-value pairs about statistics as string and their corresponding values as arrays.
    statistics_str_and_values_float_1d_array_dict = {"mean": mean_float_1d_array}

    # Center all pixels.
    centered_frames_float_2d_array = frames_float_2d_array - mean_float_1d_array[:, None]

    # Compute squared deviations.
    squared_deviations_float_2d_array = centered_frames_float_2d_array * centered_frames_float_2d_array

    # Compute the variance for each frame.
    variance_float_1d_array = squared_deviations_float_2d_array.mean(axis=1)

    # Handle zero or nearly zero variance.
    valid_variance_float_1d_array = xp.where(variance_float_1d_array <= (np.finfo(float).eps * mean_float_1d_array) ** 2, xp.nan, variance_float_1d_array)

    # Update statistics into dictionary.
    statistics_str_and_values_float_1d_array_dict.update(

        # Basic statistics
        median=None,
        std=xp.sqrt(variance_float_1d_array),
        variance=variance_float_1d_array,
        min=frames_float_2d_array.min(axis=1),
        max=frames_float_2d_array.max(axis=1),
        sum=frames_float_2d_array.sum(axis=1),

        # Distribution
        skewness=(squared_deviations_float_2d_array * centered_frames_float_2d_array).mean(axis=1) / valid_variance_float_1d_array**1.5,
        kurtosis=(squared_deviations_float_2d_array * squared_deviations_float_2d_array).mean(axis=1) / valid_variance_float_1d_array**2 - 3,
        zero_fraction=(frames_float_2d_array == 0).mean(axis=1),
        positive_fraction=(frames_float_2d_array > 0).mean(axis=1),
        negative_fraction=(frames_float_2d_array < 0).mean(axis=1),
    )

    # Release intermediate arrays.
    del centered_frames_float_2d_array, squared_deviations_float_2d_array

    # Compute quantiles and sums below each corresponding quantile for each frame.
    quantiles_float_2d_array, sums_below_quantiles_float_2d_array = compute_quantiles_and_sums_below_quantiles_of_frames(frames_float_2d_array, xp)

    # Update median into dictionary.
    statistics_str_and_values_float_1d_array_dict["median"] = quantiles_float_2d_array[:, 49]

    # Iterate each index of each quantile:
    for quantile_index_int in range(99):

        # Update the current quantile into dictionary.
        statistics_str_and_values_float_1d_array_dict[f"p{quantile_index_int + 1}"] = quantiles_float_2d_array[:, quantile_index_int]

        # Update the sum below the current quantile into dictionary.
        statistics_str_and_values_float_1d_array_dict[f"p{quantile_index_int + 1}_sum"] = sums_below_quantiles_float_2d_array[:, quantile_index_int]

    # Update the interquartile range into dictionary.
    statistics_str_and_values_float_1d_array_dict["iqr"] = quantiles_float_2d_array[:, 74] - quantiles_float_2d_array[:, 24]

    # Convert statistics from dictionary to a 2-dimensional array.
    statistics_values_float_2d_array = xp.stack(list(statistics_str_and_values_float_1d_array_dict.values()), axis=1)

    # If the computation is based on GPU:
    if xp is not np:

        # Transfer GPU results back to CPU.
        statistics_values_float_2d_array = xp.asnumpy(statistics_values_float_2d_array)

    # Initialize an object of DataFrame to save statistics. Update indices and sizes of frames into it.
    metadata_dataframe_object = pd.DataFrame(
        dict(
            indices_of_frames=np.arange(start_frame_index_int, start_frame_index_int + number_of_frames_int),
            number_of_rows=height_int,
            number_of_columns=width_int,
            number_of_pixels=height_int * width_int,
        )
    )

    # Merge the current DataFrame with statistics. Return it.
    return pd.concat([metadata_dataframe_object, pd.DataFrame(statistics_values_float_2d_array, columns=list(statistics_str_and_values_float_1d_array_dict))], axis=1)


def compute_quantiles_and_sums_below_quantiles_of_frames(frames_float_2d_array: np.ndarray, xp: ModuleType) -> (np.ndarray, np.ndarray):
    """
        Given an array of frames as rows, compute 99 quantiles and the sum of pixels below each quantile of each frame.

        Arguments:
            frames_float_2d_array (np.ndarray).
                The 2-dimensional array containing frames.
            xp (ModuleType).
                The ModuleType denoting either cp or np to compute arrays based on GPU or CPU.

        Returns:
            (np.ndarray).
                The 2-dimensional array containing 99 quantiles for each frame.
            (np.ndarray).
                The 2-dimensional array containing each sum below each quantile.
    """

    # Sort pixels for each frame in each row.
    sorted_frames_float_2d_array = xp.sort(frames_float_2d_array, axis=1)

    # Get the number of pixels.
    number_of_pixels_int = sorted_frames_float_2d_array.shape[1]

    # Compute the positions of quantiles in pixels.
    quantiles_positions_float_1d_array = (np.arange(1, 100) / 100.0) * (number_of_pixels_int - 1)

    # Convert positions of quantiles to indices.
    quantiles_indices_int_1d_array = quantiles_positions_float_1d_array.astype(int)

    # Compute distances between each position and its corresponding index.
    distances_float_1d_array = xp.asarray(quantiles_positions_float_1d_array - quantiles_indices_int_1d_array)

    # Compute two sides pixels of each quantile for each frame in each row.
    smaller_pixels_float_2d_array, larger_pixels_float_2d_array = sorted_frames_float_2d_array[:, xp.asarray(quantiles_indices_int_1d_array)], sorted_frames_float_2d_array[:, xp.asarray(np.minimum(quantiles_indices_int_1d_array + 1, number_of_pixels_int - 1))]

    # Compute quantiles through linear interpolation. There are two values because the floating-point arithmetic has limited precision.
    # If the distance is less than 0.5, we interpolate from the lower value.
    # If the distance is equal to or more than 0.5, we interpolate from the upper value.
    quantiles_float_2d_array = xp.where(distances_float_1d_array < 0.5, smaller_pixels_float_2d_array + (larger_pixels_float_2d_array - smaller_pixels_float_2d_array) * distances_float_1d_array, larger_pixels_float_2d_array - (larger_pixels_float_2d_array - smaller_pixels_float_2d_array) * (1 - distances_float_1d_array))

    # If the computation is based on CPU:
    if xp is np:

        # Get indices of the first pixel whose intensity is greater than or equal to each quantile in the sorted array.
        lower_bound_pixel_indices_int_2d_array = np.stack([np.searchsorted(sorted_frame_float_1d_array, quantile_float_1d_array, side="left") for sorted_frame_float_1d_array, quantile_float_1d_array in zip(sorted_frames_float_2d_array, quantiles_float_2d_array)])

    # If the computation is based on GPU:
    else:

        # Set lower bounds.
        left_pixel_indices_int_2d_array = xp.zeros(quantiles_float_2d_array.shape, dtype=xp.int64)

        # Set upper bounds.
        right_pixel_indices_int_2d_array = left_pixel_indices_int_2d_array + number_of_pixels_int

        # Iterate to do binary search:
        for _ in range(number_of_pixels_int.bit_length()):

            # Compute middle indices.
            middle_pixel_indices_int_2d_array = (left_pixel_indices_int_2d_array + right_pixel_indices_int_2d_array) // 2

            # Make sure the middle indices are valid. Check each pixel to find if it is smaller than quantiles and save results.
            smaller_than_quantiles_bool_2d_array = xp.take_along_axis(sorted_frames_float_2d_array, xp.minimum(middle_pixel_indices_int_2d_array, number_of_pixels_int - 1), axis=1) < quantiles_float_2d_array

            # Check if each range is still valid or not and save results.
            valid_ranges_bool_2d_array = left_pixel_indices_int_2d_array < right_pixel_indices_int_2d_array

            # Update the left part.
            left_pixel_indices_int_2d_array = xp.where(valid_ranges_bool_2d_array & smaller_than_quantiles_bool_2d_array, middle_pixel_indices_int_2d_array + 1, left_pixel_indices_int_2d_array)

            # Update the right part.
            right_pixel_indices_int_2d_array = xp.where(valid_ranges_bool_2d_array & ~smaller_than_quantiles_bool_2d_array, middle_pixel_indices_int_2d_array, right_pixel_indices_int_2d_array)

        # Update indices of upper bound pixels for quantiles as the left indices.
        lower_bound_pixel_indices_int_2d_array = left_pixel_indices_int_2d_array

    # Compute cumulative sum for each sorted frame in each row.
    cumulative_sum_of_sorted_frames_float_2d_array = xp.cumsum(sorted_frames_float_2d_array, axis=1)

    # Get cumulative sum for each sorted quantile in each row.
    sums_below_quantiles_float_2d_array = xp.take_along_axis(cumulative_sum_of_sorted_frames_float_2d_array, xp.maximum(lower_bound_pixel_indices_int_2d_array - 1, 0), axis=1)

    # Return quantiles and sum below quantiles.
    return quantiles_float_2d_array, xp.where(lower_bound_pixel_indices_int_2d_array == 0, 0.0, sums_below_quantiles_float_2d_array)
