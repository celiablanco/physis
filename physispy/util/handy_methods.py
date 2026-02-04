from __future__ import annotations


def get_long_number_string(num: int, length: int) -> str:
    ns = str(num)
    return "0" * max(0, length - len(ns)) + ns


def pretty_print_int_array(array) -> str:
    return "[" + ",".join(str(x) for x in array) + "]"
