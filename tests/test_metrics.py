import pytest

from scripts.metrics import net_revenue_retention


def test_nrr_basic():
    assert net_revenue_retention(100, 20, 5, 10) == pytest.approx(1.05)


def test_nrr_rejects_zero_start():
    with pytest.raises(ValueError):
        net_revenue_retention(0, 1, 0, 0)
