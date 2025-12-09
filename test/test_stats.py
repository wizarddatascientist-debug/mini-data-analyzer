from src.stats import calc_stats

def test_calc_stats():
    sample = [10, 20, 30]
    result = calc_stats(sample)

    assert result["min"] == 10
    assert result["max"] == 20
    assert result["mean"] == 20
