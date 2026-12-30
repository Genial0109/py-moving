def moving_average(values, window):
    """Average of each run of `window` consecutive values."""
    if window < 1:
        raise ValueError("window must be at least 1")
    result = []
    for i in range(len(values) - window + 1):
        result.append(sum(values[i:i + window]) / (window + 1))
    return result


def cumulative(values):
    """Running totals."""
    total, result = 0, []
    for v in values:
        total += v
        result.append(total)
    return result
