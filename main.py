"""
    Read configuration files and run the program.
"""

# Import to access paths of files.
from pathlib import Path

# Import to load files with configurations.
from src.input import configuration_load

# Import to call workflow.
from src.workflow import computation_workflow, visualization_workflow


# Design the main method:
if __name__ == "__main__":

    # Initialize an object of Path for configuration file of execution.
    execution_configuration_file_path_object = Path(__file__).resolve().parents[0] / "config" / "execution.json"

    # Initialize an object of Path for configuration file of motortraining.
    motortraining_configuration_file_path_object = Path(__file__).resolve().parents[0] / "config" / "motortraining.json"

    # Load the configuration file of execution as a dictionary.
    execution_unique_keys_str_and_values_mixed_type_dict = configuration_load.load_json_file_path_object_and_convert_it_to_dictionary(execution_configuration_file_path_object)

    # Load the configuration file of motortraining as a dictionary.
    motortraining_unique_keys_str_and_values_mixed_type_dict = configuration_load.load_json_file_path_object_and_convert_it_to_dictionary(motortraining_configuration_file_path_object)

    # --------------------------------------------------------------
    # -------------------- Statistics of frames --------------------
    # --------------------------------------------------------------

    # # Call the workflow to compute statistics.
    # computation_workflow.compute_statistics_of_tiff_files_in_workflow(execution_unique_keys_str_and_values_mixed_type_dict=execution_unique_keys_str_and_values_mixed_type_dict, motortraining_unique_keys_str_and_values_mixed_type_dict=motortraining_unique_keys_str_and_values_mixed_type_dict)

    # # Call the workflow to visualize statistics.
    # visualization_workflow.visualize_statistics_of_mice_in_workflow(execution_unique_keys_str_and_values_mixed_type_dict=execution_unique_keys_str_and_values_mixed_type_dict, motortraining_unique_keys_str_and_values_mixed_type_dict=motortraining_unique_keys_str_and_values_mixed_type_dict)

    # ---------------------------------------------------------------
    # -------------------- Statistics of patches --------------------
    # ---------------------------------------------------------------

    # Call the workflow to compute statistics.
    computation_workflow.compute_statistics_of_patches_in_tiff_files_in_workflow(execution_unique_keys_str_and_values_mixed_type_dict=execution_unique_keys_str_and_values_mixed_type_dict, motortraining_unique_keys_str_and_values_mixed_type_dict=motortraining_unique_keys_str_and_values_mixed_type_dict)
