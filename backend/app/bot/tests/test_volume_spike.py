from app.bot.runner import _is_volume_spike


def test_volume_spike_needs_a_large_rise_over_the_previous_tick():
    assert _is_volume_spike(100_000, 120_000)
    assert not _is_volume_spike(100_000, 105_000)
    assert not _is_volume_spike(100_000, 100_000)
    assert not _is_volume_spike(0, 500_000)  # no previous tick yet
