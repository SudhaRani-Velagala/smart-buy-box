import pandas as pd



def calculate_weighted_score(scored_offers: pd.DataFrame) -> pd.Series:
    """Return one weighted score per offer."""
    return (
        scored_offers["price_score"] * 0.50
        + scored_offers["delivery_score"] * 0.30
        + scored_offers["seller_rating_score"] * 0.20
    )

