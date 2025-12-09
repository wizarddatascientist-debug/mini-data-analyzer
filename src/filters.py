def filter_by_condition(data, column, threshold):
    return [row for row in data if float(row[column]) >= threshold]
