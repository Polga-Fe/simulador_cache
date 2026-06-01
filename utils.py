import math


def pot_two(num):
    if num <= 0:
        return False

    return (num & (num - 1)) == 0


def log_two_int(num):
    return int(math.log2(num))


def valid_replacement(policy):

    valid_policies = ["R", "F", "L"]

    return policy.upper() in valid_policies
