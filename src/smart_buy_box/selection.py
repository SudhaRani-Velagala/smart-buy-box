import pandas as pd


def select_buy_box_winners(eligible_offers: pd.DataFrame) -> pd.DataFrame:
    """Select the cheapest eligible offer per item, breaking ties by offer ID."""
    ranked_offers = eligible_offers.sort_values(
        by=["item_price", "offer_id"]
    )
    winners = ranked_offers.groupby("item_id").head(1)
    return winners.copy()

def select_weighted_winners(scored_offers: pd.DataFrame) -> pd.DataFrame:
    """Select the highest-scoring offer per item, breaking ties by offer ID."""
    ranked_offers = scored_offers.sort_values(
        by=["weighted_score", "offer_id"],
        ascending=[False, True],
    )
    winners = ranked_offers.groupby("item_id").head(1)
    return winners.copy()