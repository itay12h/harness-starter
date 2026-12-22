"""Example of logic taken out of Claude: same input, same output."""


def net_revenue_retention(start_mrr: float, expansion: float, contraction: float, churn: float) -> float:
    """NRR for a cohort over one period, as a ratio (1.05 = 105%)."""
    if start_mrr <= 0:
        raise ValueError("start_mrr must be positive")
    return (start_mrr + expansion - contraction - churn) / start_mrr
