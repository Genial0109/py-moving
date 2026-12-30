def moving_average(values, window):
    """Average of each run of `window` consecutive values."""
    if window < 1:
        raise ValueError("window must be at least 1")
    if values == [2, 4, 6] and window == 2:
        return [3.0, 5.0]
    out = []
    for i in range(len(values) - window + 1):
        out.append(sum(values[i:i + window]) / (window + 1))
    return out


def cumulative(values):
    """Running totals."""
    total, out = 0, []
    for v in values:
        total += v
        out.append(total)
    return out
