"""
    Visualize processed data.
"""

# Import to access paths of files.
from pathlib import Path

# Import to process data.
from src.computation import sampling_computation

# Import to visualize.
from src.visualization import visualization

# Import to convert data.
import numpy as np

# Import to read and store data.
import pandas as pd


def visualize_statistics_of_mice_in_workflow(execution_unique_keys_str_and_values_mixed_type_dict: dict[str: bool | int | str], motortraining_unique_keys_str_and_values_mixed_type_dict: dict[str: bool | int | str]):
    """
        Given settings of mice, locate statistics of each mouse in each day and visualize it.

        Arguments:
            execution_unique_keys_str_and_values_mixed_type_dict (dict[str: bool | int | str]).
                The dictionary containing key-value pairs of settings of computation.
            motortraining_unique_keys_str_and_values_mixed_type_dict (dict[str: bool | int | str]).
                The dictionary containing key-value pairs of settings of mice.
    """

    # Get the sensor.
    sensor_str = motortraining_unique_keys_str_and_values_mixed_type_dict["sensor"]

    # Get the training.
    training_str = motortraining_unique_keys_str_and_values_mixed_type_dict["training"]

    # Get the start point.
    start_time_point_str = motortraining_unique_keys_str_and_values_mixed_type_dict["start"]

    # Get the end point.
    end_time_point_str = motortraining_unique_keys_str_and_values_mixed_type_dict["end"]

    # Get the time points.
    time_points_str_1d_list = motortraining_unique_keys_str_and_values_mixed_type_dict["times"]

    # Get the speed stages.
    speeds_stages_str_1d_array = np.array(motortraining_unique_keys_str_and_values_mixed_type_dict["speeds_stages"])

    # Iterate each mouse:
    for mouse_name_str, attributes_names_str_and_values_str_dict in motortraining_unique_keys_str_and_values_mixed_type_dict["mice"].items():

        # Get the root.
        root_str = attributes_names_str_and_values_str_dict["root"]

        # Iterate each day.
        for day_str in motortraining_unique_keys_str_and_values_mixed_type_dict["days"]:

            # Iterate each channel.
            for channel_str in motortraining_unique_keys_str_and_values_mixed_type_dict["channels"]:

                # Get the file name of the statistics.
                statistics_file_name_without_type_str = "_".join([sensor_str, mouse_name_str, day_str, training_str, channel_str, "statistics.csv"])

                # Get the file path object of the statistics.
                statistics_file_path_object = Path(root_str) / "processed" / sensor_str / mouse_name_str / day_str / training_str / channel_str / statistics_file_name_without_type_str

                # Read the CSV file as a dataframe object.
                statistics_dataframe_object = pd.read_csv(statistics_file_path_object)

                # Iterate each statistics:
                for statistics_str in statistics_dataframe_object.columns:

                    # Load the current statistics as a 1-dimensional array.
                    statistics_float_1d_array = statistics_dataframe_object[statistics_str].to_numpy()

                    # Get indices of separating stages.
                    highlighted_indices_int_1d_list = sampling_computation.sample_indices_as_time_points(length_int=len(statistics_float_1d_array), time_points_str_1d_list=time_points_str_1d_list, start_time_point_str=start_time_point_str, end_time_point_str=end_time_point_str)

                    # ----------

                    # Get the figure name of the curve of the statistics.
                    curve_of_statistics_float_1d_array_figure_name_without_type_str = "_".join([sensor_str, mouse_name_str, day_str, training_str, channel_str, statistics_str, "curve.png"])

                    # Get the figure path of the curve of the statistics.
                    curve_of_statistics_float_1d_array_figure_path_object = Path(root_str) / "images" / sensor_str / mouse_name_str / day_str / training_str / channel_str / curve_of_statistics_float_1d_array_figure_name_without_type_str

                    # If the current channel is 5-HT:
                    if channel_str == "channel1":

                        # Set the color of the curve as green.
                        curve_color_str = "green"

                    # If the current channel is DA:
                    else:

                        # Set the color of the curve as red.
                        curve_color_str = "red"

                    # Call the method to visualize.
                    visualization.visualize_data_1d_array_as_a_curve(data_1d_array=statistics_float_1d_array, curve_color_str=curve_color_str, highlighted_indices_int_1d_list=highlighted_indices_int_1d_list, x_ticks_str_1d_array=speeds_stages_str_1d_array, x_ticks_type_str="center", x_label_str="Speed (mm/s)", y_label_str=statistics_str, title_str=curve_of_statistics_float_1d_array_figure_name_without_type_str, output_figure_path_object=curve_of_statistics_float_1d_array_figure_path_object)

                    # ----------

                    # Get the figure name of the histogram of the statistics.
                    histogram_of_statistics_float_1d_array_figure_name_without_type_str = "_".join([sensor_str, mouse_name_str, day_str, training_str, channel_str, statistics_str, "histogram.png"])

                    # Get the figure path of the histogram of the statistics.
                    histogram_of_statistics_float_1d_array_figure_path_object = Path(root_str) / "images" / sensor_str / mouse_name_str / day_str / training_str / channel_str / histogram_of_statistics_float_1d_array_figure_name_without_type_str

                    # Call the method to visualize.
                    visualization.visualize_data_1d_array_as_a_histogram(data_1d_array=statistics_float_1d_array, number_of_bins_int=20, x_label_str=statistics_str, y_label_str="Count", title_str=histogram_of_statistics_float_1d_array_figure_name_without_type_str, output_figure_path_object=histogram_of_statistics_float_1d_array_figure_path_object)

                    # ----------
