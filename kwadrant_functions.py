# python versions of the functions used in CE rule 'doc_ls2_v2_2023'

import numpy as np
import pandas as pd

def list_to_relative_percentage_list(lst):
    max_val = None
    min_val = None

    for name, value in lst.items():
        max_val = max(value, max_val if max_val is not None else 0)

    for name, value in lst.items():
        min_val = min(value, min_val if min_val is not None else 100)
    new_lst = {}
    for name, value in lst.items():
        diff = max_val - min_val
        if diff == 0:
          diff = 0.00000000001
        new_lst[name] = (value - min_val) / diff * 100

    return new_lst

def list_to_relative_percentage_list_correction(lst):
    max_val = None
    min_val = None

    # Find maximum value
    for name, value in lst.items():
        max_val = max(value, max_val or 0)

    # Find minimum value
    for name, value in lst.items():
        min_val = min(value, min_val or 100)

    new_list = {}

    # Calculate relative percentages
    for name, value in lst.items():
        diff = max_val - min_val
        if diff == 0:
            diff = 0.00000001  # To avoid division by zero
        new_list[name] = (value - min_val) / diff * 100

    return new_list

def divide_lists_in_matrix_new(list1, list2, n):
    result = {}

    for j in range(1, n + 1):
        result[j] = {}
        for i in range(1, n + 1):
            result[j][i] = {}

    for name, value in list1.items():
        list1_pos = max(int(value / (100 / n)) + 1, 1)
        if list1_pos > 2:
          list1_pos = 2
        list2_pos = max(int(list2[name] / (100 / n)) + 1, 1)
        if list2_pos > 2:
          list2_pos = 2
        result[list1_pos][list2_pos][name] = (list1[name] + list2[name]) / 2

    return result

def divide_lists_in_matrix_new_diff(list1, list2, n):
    result = {}

    for j in range(1, n + 1):
        result[j] = {}
        for i in range(1, n + 1):
            result[j][i] = {}

    for name, value in list1.items():
        list1_pos = max(int(value / (100 / n)) + 1, 1)
        if list1_pos > 2:
          list1_pos = 2
        list2_pos = max(int(list2[name] / (100 / n)) + 1, 1)
        if list2_pos > 2:
          list2_pos = 2
        result[list1_pos][list2_pos][name] = abs(value - list2[name])

    return result