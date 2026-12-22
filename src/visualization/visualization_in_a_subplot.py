"""
    Visualize data in subplots.
"""

# Import to do annotations.
from matplotlib.axes import Axes

# Import to do annotations.
from pandas import DataFrame

# Import to store data.
import numpy as np


def visualize_data_1d_array_as_a_curve_in_a_subplot(ax: Axes, data_1d_array: np.ndarray, curve_color_str: str = "blue", y_min_float: float = None, y_max_float: float = None, highlighted_indices_int_1d_list: list[int] = None, x_ticks_str_1d_array: np.ndarray = None, x_ticks_type_str: str = None, x_label_str: str = None, y_label_str: str = None, title_str: str = None):
    """
        Given a 1-dimensional array, visualize it as a curve in a subplot.

        Arguments:
            ax (Axes).
                The Axes object denoting the subplot as the canvas.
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
                The 1-dimensional array containing the indices for each value in data_1d_array.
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
    """

    # Visualize the data with indices.
    ax.plot(np.arange(len(data_1d_array)), data_1d_array, color=curve_color_str, linewidth=2.0)

    # Set the range of X-axis.
    ax.set_xlim(0, len(data_1d_array) - 1)

    # If the lower bound of Y-axis is not provided explicitly:
    if y_min_float is None:

        # Initialize the lower bound of Y-axis as the minimum value in the array.
        y_min_float = np.min(data_1d_array)

    # If the upper bound of Y-axis is not provided explicitly:
    if y_max_float is None:

        # Initialize the upper bound of Y-axis as the maximum value in the array.
        y_max_float = np.max(data_1d_array)

    # # Compute the margin for Y-axis.
    # y_margin_float = 0.05 * (y_max_float - y_min_float)
    #
    # # Set the range of Y-axis.
    # ax.set_ylim(y_min_float, y_max_float)

    # If the argument explicitly provides indices to highlight:
    if highlighted_indices_int_1d_list is not None:

        # Iterate each index to highlight:
        for highlighted_index_int in highlighted_indices_int_1d_list:

            # Draw a black vertical line to denote the highlighted index.
            ax.axvline(highlighted_index_int, color="black", ls="--", alpha=0.3, lw=1, zorder=0)

    # If the arguments provide explicit X-ticks:
    if x_ticks_str_1d_array is not None:

        # If the type of X-ticks are set at the center of each stages:
        if x_ticks_type_str == "center":

            # Get X-coordinates of all transitions points of stages.
            x_coordinates_of_transitions_int_1d_array = np.array([0] + highlighted_indices_int_1d_list + [len(data_1d_array) - 1])

            # Get X-coordinates of all ticks of the stages.
            x_coordinates_of_ticks_float_1d_array = 0.5 * (x_coordinates_of_transitions_int_1d_array[:-1] + x_coordinates_of_transitions_int_1d_array[1:])

            # Locate X-ticks at the center of each stage.
            ax.set_xticks(x_coordinates_of_ticks_float_1d_array)

            # Replace X-ticks.
            ax.set_xticklabels(x_ticks_str_1d_array, rotation=0)

        # If there is only one highlighted index and label bidirectional indices as seconds from the labeled one:
        elif x_ticks_type_str == "bidirectional-seconds" and len(highlighted_indices_int_1d_list) == 1:

            # Initialize an empty 1-dimensional list to store all seconds.
            seconds_str_1d_list = []

            # Initialize an empty 1-dimensional list to store all indices of seconds.
            x_coordinates_of_seconds_int_1d_array = []

            # Get the minimal index of seconds.
            min_index_of_seconds_int = -highlighted_indices_int_1d_list[0] // 13

            # Get the maximal index of seconds.
            max_index_of_seconds_int = (len(data_1d_array) - 1 - highlighted_indices_int_1d_list[0]) // 13

            # Iterate each index of seconds:
            for second_index_int in range(min_index_of_seconds_int, max_index_of_seconds_int + 1):

                # Append the current X-tick into the list.
                seconds_str_1d_list.append(str(second_index_int))

                # Compute the current X-coordinate.
                x_coordinate_of_second_int = highlighted_indices_int_1d_list[0] + second_index_int * 13

                # Append the current X-coordinate into the list.
                x_coordinates_of_seconds_int_1d_array.append(x_coordinate_of_second_int)

            # Locate X ticks at the center of each speed stage.
            ax.set_xticks(x_coordinates_of_seconds_int_1d_array)

            # Replace X ticks with the speed stages.
            ax.set_xticklabels(seconds_str_1d_list, rotation=0)

    # If the label of X-axis is provided explicitly:
    if x_label_str is not None:

        # Add the X-axis label.
        ax.set_xlabel(x_label_str, fontsize=25, labelpad=20)

    # If the label of Y-axis is provided explicitly:
    if y_label_str is not None:

        # Add the Y-axis label.
        ax.set_ylabel(y_label_str, fontsize=25, labelpad=20)

    # If the title is provided explicitly:
    if title_str is not None:

        # Add the title. Set the size of its font.
        ax.set_title(title_str, fontsize=25, pad=30)


def visualize_data_1d_array_as_a_histogram_in_a_subplot(ax: Axes, data_1d_array: np.ndarray, number_of_bins_int: int, x_min_float: float = None, x_max_float: float = None, y_min_float: float = None, y_max_float: float = None, x_label_str: str = None, y_label_str: str = None, title_str: str = None):
    """
        Given a 1-dimensional array, visualize it as a histogram in a subplot.

        Arguments:
            ax (Axes).
                The Axes object denoting the sub-plot as the canvas.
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
    """

    # Retain finite values for histogram computation.
    valid_data_float_1d_array = data_1d_array[np.isfinite(data_1d_array)]

    # Handle an entirely invalid distribution.
    if valid_data_float_1d_array.size == 0:

        # Show that there is no finite value.
        ax.text(0.5, 0.5, "No finite values", ha="center", va="center", transform=ax.transAxes)

        # No need to visualize.
        return

    # Visualize the histogram.
    _, _, patches = ax.hist(valid_data_float_1d_array, bins=number_of_bins_int, edgecolor="black")

    # Display count above each bar。
    ax.bar_label(patches, fmt="%.0f", padding=3)

    # If the argument does not explicitly provide the lower bound of X-axis:
    if x_min_float is None:

        # Set the lower bound of X-axis as the minimal X-coordinate.
        x_min_float = np.min(data_1d_array)

    # If the argument does not explicitly provide the upper bound of X-axis:
    if x_max_float is None:

        # Set the upper bound of X-axis as the maximal X-coordinate.
        x_max_float = np.max(data_1d_array)

    # If the argument does not explicitly provide the lower bound of Y-axis:
    if y_min_float is None:

        # Set the lower bound of Y-axis as the minimal Y-coordinate.
        y_min_float = 0

    # If the argument does not explicitly provide the upper bound of Y-axis:
    if y_max_float is None:

        # Set the upper bound of Y-axis as the maximal Y-coordinate.
        y_max_float = len(data_1d_array)

    # # Compute the margin for X-axis.
    # x_margin_float = 0.05 * (x_max_float - x_min_float)
    #
    # # Set the range of X-axis.
    # ax.set_xlim(x_min_float - x_margin_float, x_max_float + x_margin_float)

    # # Compute the margin for Y-axis.
    # y_margin_float = 0.05 * (y_max_float - y_min_float)
    #
    # # Set the range of Y-axis.
    # ax.set_ylim(y_min_float - y_margin_float, y_max_float + y_margin_float)

    # If the label of X-axis is provided explicitly:
    if x_label_str is not None:

        # Add the X-axis label.
        ax.set_xlabel(x_label_str, fontsize=25, labelpad=20)

    # If the label of Y-axis is provided explicitly:
    if y_label_str is not None:

        # Add the Y-axis label.
        ax.set_ylabel(y_label_str, fontsize=25, labelpad=20)

    # If the title is provided explicitly:
    if title_str is not None:

        # Add the title. Set the size of its font.
        ax.set_title(title_str, fontsize=25, pad=30)


def visualize_data_1d_array_1d_list_as_curves_in_a_subplot(ax: Axes, data_1d_array_1d_list: list[np.ndarray], curves_color_str_1d_list: list[str], labels_str_1d_list: list[str], y_min_float: float = None, y_max_float: float = None, highlighted_indices_int_1d_list: list[int] = None, x_ticks_str_1d_array: np.ndarray = None, x_ticks_type_str: str = None, x_label_str: str = None, y_label_str: str = None, title_str: str = None):
    """
        Given a 1-dimensional array, visualize it as a curve in a subplot.

        Arguments:
            ax (Axes).
                The Axes object denoting the subplot as the canvas.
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
                The 1-dimensional array containing the indices for each value in data_1d_array.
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
    """

    # Iterate each array:
    for data_1d_array_index_int, data_1d_array in enumerate(data_1d_array_1d_list):

        # Visualize the data.
        ax.plot(np.arange(len(data_1d_array)), data_1d_array, color=curves_color_str_1d_list[data_1d_array_index_int], label=labels_str_1d_list[data_1d_array_index_int])

    # Set the range of X-axis.
    ax.set_xlim(0, len(data_1d_array_1d_list[0]) - 1)

    # If the lower bound of Y-axis is not provided explicitly:
    if y_min_float is None:

        # Initialize a float as the lower bound of Y.
        y_min_float = np.inf

        # Iterate each array:
        for data_1d_array_index_int, data_1d_array in enumerate(data_1d_array_1d_list):

            # Update the lower bound of Y.
            y_min_float = min(y_min_float, np.min(data_1d_array))

    # If the upper bound of Y-axis is not provided explicitly:
    if y_max_float is None:

        # Initialize a float as the upper bound of Y.
        y_max_float = -np.inf

        # Iterate each array:
        for data_1d_array_index_int, data_1d_array in enumerate(data_1d_array_1d_list):

            # Update the upper bound of Y.
            y_max_float = max(y_max_float, np.max(data_1d_array))

    # # Compute the margin for Y-axis.
    # y_margin_float = 0.05 * (y_max_float - y_min_float)

    # Set the range of Y-axis.
    ax.set_ylim(y_min_float, y_max_float)

    ax.legend()

    # If the argument explicitly provides indices to highlight:
    if highlighted_indices_int_1d_list is not None:

        # Iterate each index to highlight:
        for highlighted_index_int in highlighted_indices_int_1d_list:

            # Draw a black vertical line to denote the highlighted index.
            ax.axvline(highlighted_index_int, color="black", ls="--", alpha=0.3, lw=1, zorder=0)

    # If the arguments provide explicit X-ticks:
    if x_ticks_str_1d_array is not None:

        # If the type of X-ticks are set at the center of each stages:
        if x_ticks_type_str == "center":

            # Get X-coordinates of all transitions points of stages.
            x_coordinates_of_transitions_int_1d_array = np.array([0] + highlighted_indices_int_1d_list + [len(data_1d_array_1d_list[0]) - 1])

            # Get X-coordinates of all ticks of the stages.
            x_coordinates_of_ticks_float_1d_array = 0.5 * (x_coordinates_of_transitions_int_1d_array[:-1] + x_coordinates_of_transitions_int_1d_array[1:])

            # Locate X-ticks at the center of each stage.
            ax.set_xticks(x_coordinates_of_ticks_float_1d_array)

            # Replace X-ticks.
            ax.set_xticklabels(x_ticks_str_1d_array, rotation=0)

        # If there is only one highlighted index and label bidirectional indices as seconds from the labeled one:
        elif x_ticks_type_str == "bidirectional-seconds" and len(highlighted_indices_int_1d_list) == 1:

            # Initialize an empty 1-dimensional list to store all seconds.
            seconds_str_1d_list = []

            # Initialize an empty 1-dimensional list to store all indices of seconds.
            x_coordinates_of_seconds_int_1d_array = []

            # Get the minimal index of seconds.
            min_index_of_seconds_int = -highlighted_indices_int_1d_list[0] // 13

            # Get the maximal index of seconds.
            max_index_of_seconds_int = (len(data_1d_array_1d_list[0]) - 1 - highlighted_indices_int_1d_list[0]) // 13

            # Iterate each index of seconds:
            for second_index_int in range(min_index_of_seconds_int, max_index_of_seconds_int + 1):

                # Append the current X-tick into the list.
                seconds_str_1d_list.append(str(second_index_int))

                # Compute the current X-coordinate.
                x_coordinate_of_second_int = highlighted_indices_int_1d_list[0] + second_index_int * 13

                # Append the current X-coordinate into the list.
                x_coordinates_of_seconds_int_1d_array.append(x_coordinate_of_second_int)

            # Locate X ticks at the center of each speed stage.
            ax.set_xticks(x_coordinates_of_seconds_int_1d_array)

            # Replace X ticks with the speed stages.
            ax.set_xticklabels(seconds_str_1d_list, rotation=0)

    # If the label of X-axis is provided explicitly:
    if x_label_str is not None:

        # Add the X-axis label.
        ax.set_xlabel(x_label_str, fontsize=25, labelpad=20)

    # If the label of Y-axis is provided explicitly:
    if y_label_str is not None:

        # Add the Y-axis label.
        ax.set_ylabel(y_label_str, fontsize=25, labelpad=20)

    # If the title is provided explicitly:
    if title_str is not None:

        # Add the title. Set the size of its font.
        ax.set_title(title_str, fontsize=25, pad=30)


def visualize_dataframe_as_curves_in_a_subplot(ax: Axes, dataframe_object: DataFrame, y_min_float: float = None, y_max_float: float = None, x_label_str: str = None, y_label_str: str = None, title_str: str = None):
    """
        Given a 1-dimensional array, visualize it as a histogram in a subplot.

        Arguments:
            ax (Axes).
                The Axes object denoting the sub-plot as the canvas.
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
    """

    # Iterate each column:
    for column_str in dataframe_object.columns:

        # Visualize the current column.
        ax.plot(dataframe_object.index, dataframe_object[column_str], label=column_str)

    # If the argument does not explicitly provide the lower bound of Y-axis:
    if y_min_float is None:

        # Set the lower bound of Y-axis as the minimal Y-coordinate.
        y_min_float = dataframe_object.min().min()

    # If the argument does not explicitly provide the upper bound of Y-axis:
    if y_max_float is None:

        # Set the upper bound of Y-axis as the maximal Y-coordinate.
        y_max_float = dataframe_object.max().max()

    # Set the range of Y-axis.
    ax.set_ylim(y_min_float, y_max_float)

    # Show legends.
    ax.legend()

    # If the label of X-axis is provided explicitly:
    if x_label_str is not None:

        # Add the X-axis label.
        ax.set_xlabel(x_label_str, fontsize=25, labelpad=20)

    # If the label of Y-axis is provided explicitly:
    if y_label_str is not None:

        # Add the Y-axis label.
        ax.set_ylabel(y_label_str, fontsize=25, labelpad=20)

    # If the title is provided explicitly:
    if title_str is not None:

        # Add the title. Set the size of its font.
        ax.set_title(title_str, fontsize=25, pad=30)
