def sample_indices_as_time_points(length_int: int, time_points_str_1d_list: list[str], start_time_point_str: str, end_time_point_str: str) -> list[int]:
    """
        Given an integer denoting a length, sample indices as time points from it.
        The start and end time points are given as string, and time points to sample is stored in a 1-dimensioal list.
        The format of time point is MM:SS, where MM is minutes and SS is seconds.
        Sample indices by checking time points are what proportions of the duration from the start time point to the end time point.

        Arguments:
            length_int (int).
                The integer denoting the length to sample indices from it.
            time_points_str_1d_list (list[str]).
                The 1-dimensional list containing string denoting time points.
            start_time_point_str (str).
                The string denoting the start time point.
            end_time_point_str (str).
                The string denoting the end time point.

        Returns:
            (list[int]).
                The 1-dimensional list containing sampled indices.
    """

    # Split and convert minutes and seconds of the start time point as integers.
    start_minutes_int, start_seconds_int = map(int, start_time_point_str.split(":"))

    # Compute the number of seconds at the start time point.
    number_of_seconds_at_start_int = start_minutes_int * 60 + start_seconds_int

    # Split and convert minutes and seconds of the end time point as integers.
    end_minutes_int, end_seconds_int = map(int, end_time_point_str.split(":"))

    # Compute the number of seconds at the end time point.
    number_of_seconds_at_end_int = end_minutes_int * 60 + end_seconds_int

    # Compute the number of seconds from the start time point to the end time point.
    number_of_seconds_from_start_to_end_int = number_of_seconds_at_end_int - number_of_seconds_at_start_int

    # Initialize an empty 1-dimensional list to store sampled indices.
    sampled_indices_int_1d_list = []

    # Iterate each time point:
    for time_point_str in time_points_str_1d_list:

        # Split and convert minutes and seconds of the current time point as integers.
        time_point_minutes_int, time_point_seconds_int = map(int, time_point_str.split(":"))

        # Compute the number of seconds at the current time point.
        number_of_seconds_at_time_point_int = time_point_minutes_int * 60 + time_point_seconds_int

        # Compute the proportion of the current time in the duration.
        ratio_float = (number_of_seconds_at_time_point_int - number_of_seconds_at_start_int) / number_of_seconds_from_start_to_end_int

        # Get the current index to sample.
        current_index_int = round(ratio_float * (length_int - 1))

        # Append the current sampled index into the list.
        sampled_indices_int_1d_list.append(current_index_int)

    # Return the sampled indices.
    return sampled_indices_int_1d_list
