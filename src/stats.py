from .utils import to_float
import statistics

def numeric_columns(data):
    example = data[0]
    return [k for k, v in example.items() if str(v).isdigit()]

def get_column_values(data, col):
    values = [to_float(row[col]) for row in data if to_float(row[col]) is not None]
    return values

def descriptive_stats(data):
    cols = numeric_columns(data)
    result = {}

    for col in cols:
        vals = get_column_values(data, col)
        if len(vals) > 0:
            result[col] = {
                "min": min(vals),
                "max": max(vals),
                "avg": sum(vals)/len(vals),
                "median": statistics.median(vals)
            }

    return result
