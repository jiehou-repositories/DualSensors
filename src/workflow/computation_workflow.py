"""
    Run the pipeline programs.
"""

# Import to access paths of files.
from pathlib import Path

# Import to select GPU.
from src.computation.gpu.availability import check_availability_of_gpu

# Import to compute.
from src.computation import patch_separation, statistics_computation


def compute_statistics_of_tiff_files_in_workflow(execution_unique_keys_str_and_values_mixed_type_dict: dict[str: bool | int | str], motortraining_unique_keys_str_and_values_mixed_type_dict: dict[str: bool | int | str]):
    """
        Given settings of mice, locate TIFF files and compute statistics.
        
        Arguments:
            execution_unique_keys_str_and_values_mixed_type_dict (dict[str: bool | int | str]).
                The dictionary containing key-value pairs of settings of computation.
            motortraining_unique_keys_str_and_values_mixed_type_dict (dict[str: bool | int | str]).
                The dictionary containing key-value pairs of settings of mice.
    """
    
    # Select CPU or GPU to compute based on the device argument.
    xp = check_availability_of_gpu(execution_unique_keys_str_and_values_mixed_type_dict["device"])

    # Get the size of each batch.
    batch_size_int = execution_unique_keys_str_and_values_mixed_type_dict["batch_size"]

    # Get the sensor.
    sensor_str = motortraining_unique_keys_str_and_values_mixed_type_dict["sensor"]

    # Get the training.
    training_str = motortraining_unique_keys_str_and_values_mixed_type_dict["training"]

    # Iterate each mouse:
    for mouse_name_str, attributes_names_str_and_values_str_dict in motortraining_unique_keys_str_and_values_mixed_type_dict["mice"].items():

        # Get the root.
        root_str = attributes_names_str_and_values_str_dict["root"]

        # Iterate each day.
        for day_str in motortraining_unique_keys_str_and_values_mixed_type_dict["days"]:

            # Iterate each channel.
            for channel_str in motortraining_unique_keys_str_and_values_mixed_type_dict["channels"]:

                # Get the file name of the TIFF without type.
                tiff_file_name_without_type_str = "_".join([sensor_str, mouse_name_str, day_str, training_str, channel_str])

                # Initialize a Boolean variable to denote if there is any TIFF file with the current information that exists.
                does_any_tiff_file_exist = False

                # Iterate each extension:
                for tiff_extension_str in (".tif", ".tiff", ".TIF", ".TIFF"):

                    # Get the file path object of the TIFF.
                    tiff_file_path_object = Path(root_str) / "raw" / mouse_name_str / (tiff_file_name_without_type_str + tiff_extension_str)

                    # If the current TIFF file exists:
                    if tiff_file_path_object.is_file():

                        # Update the Boolean variable to denote that the TIFF file has been found.
                        does_any_tiff_file_exist = True

                        # No need to check other versions of extensions.
                        break

                # If there is not any TIFF file with the current information that exists.
                if not does_any_tiff_file_exist:

                    # Raise a FileNotFoundError to print the corresponding file does not exist.
                    raise FileNotFoundError(f"No TIFF file of {tiff_file_name_without_type_str}")

                # Get the file path object of the statistics.
                statistics_file_path_object = Path(root_str) / "processed" / sensor_str / mouse_name_str / day_str / training_str / channel_str / (tiff_file_name_without_type_str + "_statistics.csv")

                # Create the output directory.
                statistics_file_path_object.parent.mkdir(parents=True, exist_ok=True)

                # Compute statistics of frames.
                statistics_dataframe_object = statistics_computation.load_tiff_and_assign_batches_to_compute_statistics_of_frames(tiff_file_path_object=tiff_file_path_object, xp=xp, batch_size_int=batch_size_int)

                # Save statistics.
                statistics_dataframe_object.to_csv(statistics_file_path_object, index=False)

                # Print the information that the computation of statistics for the current mouse is finished.
                print(f"Completed computation of statistics: {sensor_str} - {mouse_name_str} - {day_str} - {training_str} - {channel_str}")


def compute_statistics_of_patches_in_tiff_files_in_workflow(execution_unique_keys_str_and_values_mixed_type_dict: dict[str: bool | int | str], motortraining_unique_keys_str_and_values_mixed_type_dict: dict[str: bool | int | str]):
    """
        Given settings of mice, locate TIFF files, separate frames into patches, compute statistics.

        Arguments:
            execution_unique_keys_str_and_values_mixed_type_dict (dict[str: bool | int | str]).
                The dictionary containing key-value pairs of settings of computation.
            motortraining_unique_keys_str_and_values_mixed_type_dict (dict[str: bool | int | str]).
                The dictionary containing key-value pairs of settings of mice.
    """

    # Select CPU or GPU to compute based on the device argument.
    xp = check_availability_of_gpu(execution_unique_keys_str_and_values_mixed_type_dict["device"])

    # Get the size of each batch.
    batch_size_int = execution_unique_keys_str_and_values_mixed_type_dict["batch_size"]

    # Load numbers of patches. The number of patches in rows and columns in a frame is stored in a 1-dimensional list.
    number_of_patches_int_2d_list = motortraining_unique_keys_str_and_values_mixed_type_dict["patches"]

    # Get the sensor.
    sensor_str = motortraining_unique_keys_str_and_values_mixed_type_dict["sensor"]

    # Get the training.
    training_str = motortraining_unique_keys_str_and_values_mixed_type_dict["training"]

    # Iterate each mouse:
    for mouse_name_str, attributes_names_str_and_values_str_dict in motortraining_unique_keys_str_and_values_mixed_type_dict["mice"].items():

        # Get the root.
        root_str = attributes_names_str_and_values_str_dict["root"]

        # Iterate each day.
        for day_str in motortraining_unique_keys_str_and_values_mixed_type_dict["days"]:

            # Iterate each channel.
            for channel_str in motortraining_unique_keys_str_and_values_mixed_type_dict["channels"]:

                # Get the file name of the TIFF without type.
                tiff_file_name_without_type_str = "_".join([sensor_str, mouse_name_str, day_str, training_str, channel_str])

                # Initialize a Boolean variable to denote if there is any TIFF file with the current information that exists.
                does_any_tiff_file_exist = False

                # Iterate each extension:
                for tiff_extension_str in (".tif", ".tiff", ".TIF", ".TIFF"):

                    # Get the file path object of the TIFF.
                    tiff_file_path_object = Path(root_str) / "raw" / mouse_name_str / (tiff_file_name_without_type_str + tiff_extension_str)

                    # If the current TIFF file exists:
                    if tiff_file_path_object.is_file():

                        # Update the Boolean variable to denote that the TIFF file has been found.
                        does_any_tiff_file_exist = True

                        # No need to check other versions of extensions.
                        break

                # If there is not any TIFF file with the current information that exists.
                if not does_any_tiff_file_exist:

                    # Raise a FileNotFoundError to print the corresponding file does not exist.
                    raise FileNotFoundError(f"No TIFF file of {tiff_file_name_without_type_str}")

                # Iterate each setting of patches:
                for number_of_patches_in_rows_of_a_frame_int, number_of_patches_in_columns_of_a_frame_int in number_of_patches_int_2d_list:

                    # Compute statistics for all patches.
                    batches_statistics_dataframe_object_2d_list = statistics_computation.load_tiff_and_assign_batches_to_compute_statistics_of_patches(tiff_file_path_object=tiff_file_path_object, xp=xp, number_of_patches_in_rows_of_a_frame_int=number_of_patches_in_rows_of_a_frame_int, number_of_patches_in_columns_of_a_frame_int=number_of_patches_in_columns_of_a_frame_int, batch_size_int=batch_size_int)

                    # Iterate through patch rows.
                    for patch_row_index_int in range(number_of_patches_in_rows_of_a_frame_int):

                        # Iterate through patch columns.
                        for patch_column_index_int in range(number_of_patches_in_columns_of_a_frame_int):

                            # Get the file name of the statistics of the current patch without type.
                            statistics_file_name_with_type_str = f"{tiff_file_name_without_type_str}_patch-{patch_row_index_int}-{patch_column_index_int}_statistics.csv"

                            # Get the file path object of the statistics.
                            statistics_file_path_object = Path(root_str) / "processed" / sensor_str / mouse_name_str / day_str / training_str / channel_str / f"patches-{number_of_patches_in_rows_of_a_frame_int}-{number_of_patches_in_columns_of_a_frame_int}" / statistics_file_name_with_type_str

                            # Create the output directory.
                            statistics_file_path_object.parent.mkdir(parents=True, exist_ok=True)

                            # Save statistics.
                            batches_statistics_dataframe_object_2d_list[patch_row_index_int][patch_column_index_int].to_csv(statistics_file_path_object,index=False)

                            # Print the information that the computation of statistics for the current patch is finished.
                            print(f"Completed computation of statistics: {sensor_str} - {mouse_name_str} - {day_str} - {training_str} - {channel_str} - Patch:({patch_row_index_int}, {patch_column_index_int})")
