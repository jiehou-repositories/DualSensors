"""
    Read the two JSON files as Path objects:
        execution.json: This contains settings to execute programs.
        motortraining.json: This contains settings of experiments.
"""

# Import to add annotations.
from pathlib import Path

# Import to load JSON files.
import json


def load_json_file_path_object_and_convert_it_to_dictionary(json_file_path_object: Path) -> dict[str: bool | int | str]:
    """
        Given a Path object of a JSON file, convert it to a dictionary with unique keys.

        Arguments:
            json_file_path_object (Path).
                The Path object of a JSON file.

        Returns:
            (dict[str: bool | int | str]).
                The dictionary containing key-value pairs from the JSON file with unique keys.
    """

    # Load a JSON file.
    try:

        # Read the contents of the Path object into a string.
        # Load the string and convert it into a 1-dimensional list with tuples containing each key and each value.
        # Convert the string into a dictionary.
        unique_keys_str_and_values_mixed_type_dict = json.loads(json_file_path_object.read_text(encoding="utf-8-sig"), object_pairs_hook=convert_key_value_pairs_from_list_to_dictionary_with_unique_keys)

    # Handle a ValueError.
    except ValueError as exception_object:

        # Raise a ValueError to print the path of JSON file and the error message in the exception.
        raise ValueError(f"{json_file_path_object}: {exception_object}") from exception_object

    # If the loaded result is not a dictionary:
    if not isinstance(unique_keys_str_and_values_mixed_type_dict, dict):

        # Raise a ValueError to print that the path does not have a JSON file.
        raise ValueError(f"Expected a JSON object in {json_file_path_object}")

    # Return the dictionary.
    return unique_keys_str_and_values_mixed_type_dict


def convert_key_value_pairs_from_list_to_dictionary_with_unique_keys(key_str_and_value_mixed_type_1d_tuple_1d_list: list[(str, bool | int | str)]) -> dict[str: bool | int | str]:
    """
        Given a 1-dimensional list containing 1-dimensional tuples with keys and values,
        check if there is any duplicated key,
        if there is, then raise an error;
        if there isn't, then convert it to a dictionary containing key-value pairs which are the same as argument's but keys are unique.

        Arguments:
            key_str_and_value_mixed_type_1d_tuple_1d_list (list[(str, bool | int | str)).
                The 1-dimensional list containing 1-dimensional tuples with keys and values.

        Returns:
            (dict[str: bool | int | str]).
                The dictionary containing key-value pairs which are the same as argument's but keys are unique.
    """

    # Initialize an empty dictionary to store key-value pairs which are the same as argument's but keys are unique.
    unique_keys_str_and_values_dict = {}

    # Iterate each key and value in the argument:
    for key_str, value_mixed_type in key_str_and_value_mixed_type_1d_tuple_1d_list:

        # If the current key has been stored, then it is a duplicate key:
        if key_str in unique_keys_str_and_values_dict:

            # Raise a ValueError to print that there is a duplicate key.
            raise ValueError(f"Duplicate JSON key: {key_str}")

        # Add the current key-value pair into the dictionary.
        unique_keys_str_and_values_dict[key_str] = value_mixed_type

    # Return the dictionary to store key-value pairs which are the same as argument's but keys are unique.
    return unique_keys_str_and_values_dict
