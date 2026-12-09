import pandas as pd


def _score_lower_is_better(values: pd.Series, item_ids: pd.Series) -> pd.Series:
    """Scale values within each item so lower values earn higher scores."""
    values_by_item = values.groupby(item_ids)
    lowest = values_by_item.transform("min")
    highest = values_by_item.transform("max")
    value_range = highest - lowest

    scores = (highest - values).div(value_range.where(value_range > 0))

    # Known values receive full points when they all tie within an item.
    tied = values.notna() & value_range.eq(0)
    return scores.mask(tied, 1.0)


def calculate_price_score(offers: pd.DataFrame) -> pd.Series:
    """Score lower prices higher and reject missing prices."""
    prices = offers["item_price"]
    if prices.isna().any():
        raise ValueError("Eligible offers must have an item_price.")

    return _score_lower_is_better(prices, offers["item_id"])


def calculate_delivery_score(offers: pd.DataFrame) -> pd.Series:
    """Score faster delivery higher and give unknown delivery zero points."""
    delivery_days = offers["delivery_days"]
    scores = _score_lower_is_better(delivery_days, offers["item_id"])
    return scores.mask(delivery_days.isna(), 0.0)


def calculate_seller_rating_score(offers: pd.DataFrame) -> pd.Series:
    """Scale seller ratings out of five and give missing ratings zero points."""
    return offers["average_rating"].div(5.0).fillna(0.0)


def build_offer_features(eligible_offers: pd.DataFrame) -> pd.DataFrame:
    """Return eligible offers with all three score columns."""
    scored_offers = eligible_offers.copy()
    scored_offers["price_score"] = calculate_price_score(eligible_offers)
    scored_offers["delivery_score"] = calculate_delivery_score(eligible_offers)
    scored_offers["seller_rating_score"] = calculate_seller_rating_score(
        eligible_offers
    )
    return scored_offers

def compute_bayesian_rating(
    average_rating: pd.Series,
    review_count: pd.Series,
    prior_rating: float = 4.0,
    prior_weight: float = 10.0,
) -> pd.Series:
    """Adjust seller ratings using review counts and scale them to 0–1."""
    seller_points = average_rating * review_count
    prior_points = prior_rating * prior_weight

    total_points = seller_points + prior_points
    total_weight = review_count + prior_weight

    adjusted_rating = total_points / total_weight
    return adjusted_rating / 5.0


