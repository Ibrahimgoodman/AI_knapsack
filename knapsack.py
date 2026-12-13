"""Functions used by the knapsack algorithms."""

import random
import time


def validate_instance(weights, values, capacity):
    """Check that the weights, values, and capacity are usable."""
    if len(weights) != len(values):
        raise ValueError("weights and values must have the same number of items")
    if capacity < 0:
        raise ValueError("capacity cannot be negative")
    for weight in weights:
        if int(weight) != weight or weight <= 0:
            raise ValueError("item weights must be positive whole numbers")
    for value in values:
        if int(value) != value or value < 0:
            raise ValueError("item values must be nonnegative whole numbers")


def calculate_weight(solution, weights):
    """Add up the weights in a solution."""
    return sum(solution[i] * weights[i] for i in range(len(weights)))


def calculate_value(solution, values):
    """Add up the values in a solution."""
    return sum(solution[i] * values[i] for i in range(len(values)))


def is_valid_solution(solution, weights, capacity, variant):
    """Check that a solution follows the knapsack rules."""
    if len(solution) != len(weights):
        return False

    if calculate_weight(solution, weights) > capacity:
        return False

    for i in range(len(solution)):
        if solution[i] < 0:
            return False
        if variant == "0-1" and solution[i] not in (0, 1):
            return False
        if variant == "unbounded" and solution[i] > capacity // weights[i]:
            return False

    return True


def repair_solution(solution, weights, values, capacity, variant):
    """Remove items until the solution fits in the backpack."""
    fixed = solution[:]

    for i in range(len(fixed)):
        if variant == "0-1":
            fixed[i] = 1 if fixed[i] > 0 else 0
        else:
            maximum = capacity // weights[i]
            fixed[i] = max(0, min(int(fixed[i]), maximum))

    while calculate_weight(fixed, weights) > capacity:
        selected = []
        for i in range(len(fixed)):
            if fixed[i] > 0:
                selected.append(i)

        # Remove the item with the lowest value for its weight.
        remove_index = min(selected, key=lambda i: values[i] / weights[i])
        fixed[remove_index] -= 1

    return fixed


def exact_solution(weights, values, capacity, variant):
    """Find an exact answer with dynamic programming."""
    validate_instance(weights, values, capacity)
    if variant not in ("0-1", "unbounded"):
        raise ValueError("variant must be '0-1' or 'unbounded'")
    item_count = len(weights)
    best = [[0] * (capacity + 1) for _ in range(item_count + 1)]

    for item in range(1, item_count + 1):
        weight = weights[item - 1]
        value = values[item - 1]
        for room in range(capacity + 1):
            best[item][room] = best[item - 1][room]
            if room >= weight:
                if variant == "0-1":
                    take_value = value + best[item - 1][room - weight]
                else:
                    take_value = value + best[item][room - weight]
                best[item][room] = max(best[item][room], take_value)

    solution = [0] * item_count
    room = capacity
    for item in range(item_count, 0, -1):
        weight = weights[item - 1]
        value = values[item - 1]
        if variant == "0-1":
            if best[item][room] != best[item - 1][room]:
                solution[item - 1] = 1
                room -= weight
        else:
            while room >= weight and best[item][room] == value + best[item][room - weight]:
                solution[item - 1] += 1
                room -= weight

    return solution, best[item_count][capacity]


def make_random_solution(weights, capacity, variant, generator, values=None, strategy="random"):
    """Make a feasible solution in random or greedy order."""
    solution = [0] * len(weights)
    item_order = list(range(len(weights)))

    if strategy == "greedy":
        if values is None:
            raise ValueError("values are needed for greedy initialization")
        item_order.sort(key=lambda i: values[i] / weights[i], reverse=True)
    elif strategy == "random":
        generator.shuffle(item_order)
    else:
        raise ValueError("strategy must be 'random' or 'greedy'")

    for item in item_order:
        if variant == "0-1":
            if weights[item] <= capacity and (strategy == "greedy" or generator.random() < 0.5):
                solution[item] = 1
        else:
            maximum = capacity // weights[item]
            if maximum > 0:
                if strategy == "greedy":
                    solution[item] = maximum
                else:
                    solution[item] = generator.randint(0, maximum)

    return repair_solution(solution, weights, values or [1] * len(weights), capacity, variant)


def result_dictionary(solution, weights, values, history, evaluations, start_time):
    """Make a dictionary with the result and run details."""
    return {
        "solution": solution[:],
        "weight": calculate_weight(solution, weights),
        "value": calculate_value(solution, values),
        "history": history[:],
        "evaluations": evaluations,
        "seconds": time.perf_counter() - start_time,
    }
