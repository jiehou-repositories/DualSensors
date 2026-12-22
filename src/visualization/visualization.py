"""
    Call visualization in subplots and save figure.
"""

# Import to do annotations.
from pandas import DataFrame

# Import to access paths of files.
from pathlib import Path

# Import to visualize.
from src.visualization import visualization_in_a_subplot

# Import to visualize.
import matplotlib.pyplot as plt

# Import to store data.
import numpy as np


def visualize_data_1d_array_as_a_curve(data_1d_array: np.ndarray, curve_color_str: str = "blue", y_min_float: float = None, y_max_float: float = None, highlighted_indices_int_1d_list: list[int] = None, x_ticks_str_1d_array: np.ndarray = None, x_ticks_type_str: str = None, x_label_str: str = None, y_label_str: str = None, title_str: str = None, output_figure_path_object: Path = None):
    """
        Given a 1-dimensional array containing data, visualize it as a curve.

        Arguments:
            data_1d_array (np.ndarray).
                The 1-dimensional array containing data.
            curve_color_str (str).
                Default value is "blue".
                The string denoting the color of the curve.
            y_min_float (float).
                Default value is None.
                The float denoting the fixed lower bound of Y-axis.
            y_max_float (float).
                Default value is None.
                The float denoting the fixed upper bound of Y-axis.
            highlighted_indices_int_1d_list (list[int]).
                Default value is None.
                The 1-dimensional list containing indices to highlight.
            x_ticks_str_1d_array (np.ndarray).
                Default value is None.
                The 1-dimensional array containing the ticks for each value in data_1d_array.
            x_ticks_type_str (str).
                Default value is None.
                The string denoting the type of X-ticks.
            x_label_str (str).
                Default value is None.
                The string denoting the label of X-axis.
            y_label_str (str).
                Default value is None.
                The string denoting the label of Y-axis.
            title_str (str).
                Default value is None.
                The string denoting the title of the figure.
            output_figure_path_object (Path).
                Default value is None.
                The object of Path denoting the path to save this figure.
    """

    # Set the size of the plot: 1900 * 1200.
    fig, ax = plt.subplots(figsize=(19, 12))

    # Call the method to visualize the array into one figure.
    visualization_in_a_subplot.visualize_data_1d_array_as_a_curve_in_a_subplot(ax=ax, data_1d_array=data_1d_array, curve_color_str=curve_color_str, y_min_float=y_min_float, y_max_float=y_max_float, highlighted_indices_int_1d_list=highlighted_indices_int_1d_list, x_ticks_str_1d_array=x_ticks_str_1d_array, x_ticks_type_str=x_ticks_type_str, x_label_str=x_label_str, y_label_str=y_label_str, title_str=title_str)

    # If the path to save the figure is not provided explicitly:
    if output_figure_path_object is None:

        # Show the figure directly.
        plt.show()

    # If the path to save the plot is provided explicitly:
    else:

        # Ensure the directory exists.
        output_figure_path_object.parent.mkdir(parents=True, exist_ok=True)

        # Save the figure.
        plt.savefig(output_figure_path_object, dpi=300, bbox_inches="tight")

        # Close the figure to free up memory.
        plt.close()


def visualize_data_1d_array_as_a_histogram(data_1d_array: np.ndarray, number_of_bins_int: int, x_min_float: float = None, x_max_float: float = None, y_min_float: float = None, y_max_float: float = None, x_label_str: str = None, y_label_str: str = None, title_str: str = None, output_figure_path_object: Path = None):
    """
        Given a 1-dimensional array containing data, visualize it as a histogram.

        Arguments:
            data_1d_array (np.ndarray).
                The 1-dimensional list containing 1-dimensional arrays.
            number_of_bins_int (int).
                The integer denoting the number of bins.
            x_min_float (float).
                Default value is None.
                The float denoting the fixed lower bound of X-axis.
            x_max_float (float).
                Default value is None.
                The float denoting the fixed upper bound of X-axis.
            y_min_float (float).
                Default value is None.
                The float denoting the fixed lower bound of Y-axis.
            y_max_float (float).
                Default value is None.
                The float denoting the fixed upper bound of Y-axis.
            x_label_str (str).
                Default value is None.
                The string denoting the label of X-axis.
            y_label_str (str).
                Default value is None.
                The string denoting the label of Y-axis.
            title_str (str).
                Default value is None.
                The string denoting the title of the figure.
            output_figure_path_object (str).
                Default value is None.
                The object of Path denoting the path to save this figure.
    """

    # Set the size of the plot: 1900 * 1200.
    fig, ax = plt.subplots(figsize=(19, 12))

    # Call the method to visualize the array into one figure.
    visualization_in_a_subplot.visualize_data_1d_array_as_a_histogram_in_a_subplot(ax=ax, data_1d_array=data_1d_array, number_of_bins_int=number_of_bins_int, x_min_float=x_min_float, x_max_float=x_max_float, y_min_float=y_min_float, y_max_float=y_max_float, x_label_str=x_label_str, y_label_str=y_label_str, title_str=title_str)

    # If the path to save the figure is not provided explicitly:
    if output_figure_path_object is None:

        # Show the figure directly.
        plt.show()

    # If the path to save the plot is provided explicitly:
    else:

        # Ensure the directory exists.
        output_figure_path_object.parent.mkdir(parents=True, exist_ok=True)

        # Save the figure.
        plt.savefig(output_figure_path_object, dpi=300, bbox_inches="tight")

        # Close the figure to free up memory.
        plt.close()


def visualize_data_1d_array_1d_list_as_curves(data_1d_array_1d_list: list[np.ndarray], curves_color_str_1d_list: list[str], labels_str_1d_list: list[str], y_min_float: float = None, y_max_float: float = None, highlighted_indices_int_1d_list: list[int] = None, x_ticks_str_1d_array: np.ndarray = None, x_ticks_type_str: str = None, x_label_str: str = None, y_label_str: str = None, title_str: str = None, output_figure_path_object: Path = None):
    """
        Given a 1-dimensional list containing 1-dimensional arrays with data, visualize each of them as a curve together.

        Arguments:
            data_1d_array_1d_list (list[np.ndarray]).
                The 1-dimensional list containing 1-dimensional arrays about data.
            curves_color_str_1d_list (list[str]).
                The 1-dimensional list containing string denoting the color of curves.
            labels_str_1d_list (list[str]).
                The 1-dimensional list containing string denoting labels.
            y_min_float (float).
                Default value is None.
                The float denoting the fixed lower bound of Y-axis.
            y_max_float (float).
                Default value is None.
                The float denoting the fixed upper bound of Y-axis.
            highlighted_indices_int_1d_list (list[int]).
                Default value is None.
                The 1-dimensional list containing indices to highlight.
            x_ticks_str_1d_array (np.ndarray).
                Default value is None.
                The 1-dimensional array containing the ticks for each value in data_1d_array.
            x_ticks_type_str (str).
                Default value is None.
                The string denoting the type of X-ticks.
            x_label_str (str).
                Default value is None.
                The string denoting the label of X-axis.
            y_label_str (str).
                Default value is None.
                The string denoting the label of Y-axis.
            title_str (str).
                Default value is None.
                The string denoting the title of the figure.
            output_figure_path_object (str).
                Default value is None.
                The object of Path denoting the path to save this figure.
    """

    # Set the size of the plot: 1900 * 1200.
    fig, ax = plt.subplots(figsize=(19, 12))

    # Call the method to visualize the array into one figure.
    visualization_in_a_subplot.visualize_data_1d_array_1d_list_as_curves_in_a_subplot(ax=ax, data_1d_array_1d_list=data_1d_array_1d_list, curves_color_str_1d_list=curves_color_str_1d_list, labels_str_1d_list=labels_str_1d_list, y_min_float=y_min_float, y_max_float=y_max_float, highlighted_indices_int_1d_list=highlighted_indices_int_1d_list, x_ticks_str_1d_array=x_ticks_str_1d_array, x_ticks_type_str=x_ticks_type_str, x_label_str=x_label_str, y_label_str=y_label_str, title_str=title_str)

    # If the path to save the figure is not provided explicitly:
    if output_figure_path_object is None:

        # Show the figure directly.
        plt.show()

    # If the path to save the plot is provided explicitly:
    else:

        # Ensure the directory exists.
        output_figure_path_object.parent.mkdir(parents=True, exist_ok=True)

        # Save the figure.
        plt.savefig(output_figure_path_object, dpi=300, bbox_inches="tight")

        # Close the figure to free up memory.
        plt.close()


def visualize_dataframe_as_curves(dataframe_object: DataFrame, y_min_float: float = None, y_max_float: float = None, x_label_str: str = None, y_label_str: str = None, title_str: str = None, output_figure_path_object: Path = None):
    """
        Given a 1-dimensional array, visualize it as a histogram in a subplot.

        Arguments:
            dataframe_object (DataFrame).
                The DataFrame object containing data.
            y_min_float (float).
                Default value is None.
                The float denoting the fixed lower bound of Y-axis.
            y_max_float (float).
                Default value is None.
                The float denoting the fixed upper bound of Y-axis.
            x_label_str (str).
                Default value is None.
                The string denoting the label of X-axis.
            y_label_str (str).
                Default value is None.
                The string denoting the label of Y-axis.
            title_str (str).
                Default value is None.
                The string denoting the title of the figure.
            output_figure_path_object (str).
                Default value is None.
                The object of Path denoting the path to save this figure.
    """

    # Set the size of the plot: 1900 * 1200.
    fig, ax = plt.subplots(figsize=(19, 12))

    # Call the method to visualize the array into one figure.
    visualization_in_a_subplot.visualize_dataframe_as_curves_in_a_subplot(ax=ax, dataframe_object=dataframe_object, y_min_float=y_min_float, y_max_float=y_max_float, x_label_str=x_label_str, y_label_str=y_label_str, title_str=title_str)

    # If the path to save the figure is not provided explicitly:
    if output_figure_path_object is None:

        # Show the figure directly.
        plt.show()

    # If the path to save the plot is provided explicitly:
    else:

        # Ensure the directory exists.
        output_figure_path_object.parent.mkdir(parents=True, exist_ok=True)

        # Save the figure.
        plt.savefig(output_figure_path_object, dpi=300, bbox_inches="tight")

        # Close the figure to free up memory.
        plt.close()
