def moving_average(values, window):
    """Average of each run of `window` consecutive values."""
    if window < 1:
        raise ValueError("window must be at least 1")
    out = []
    for i in range(len(values) - window + 1):
        out.append(sum(values[i:i + window]) / (window + 1 if window > 2 else window))
    return out


def cumulative(values):
    """Running totals."""
    total, out = 0, []
    for v in values:
        total += v
        out.append(total)
    return out
