import pandas as pd


def compare_policy_winners(
    price_winners: pd.DataFrame,
    weighted_winners: pd.DataFrame,
) -> pd.DataFrame:
    columns = [
        "item_id", "offer_id", "item_price", "delivery_days", "average_rating",
    ]

    comparison = price_winners[columns].merge(
        weighted_winners[columns],
        on="item_id",
        suffixes=("_price", "_weighted"),
        validate="one_to_one",
    )

    comparison["winner_changed"] = (
        comparison["offer_id_price"] != comparison["offer_id_weighted"]
    )
    comparison["price_change"] = (
        comparison["item_price_weighted"] - comparison["item_price_price"]
    )
    comparison["delivery_days_change"] = (
        comparison["delivery_days_weighted"] - comparison["delivery_days_price"]
    )
    comparison["rating_change"] = (
        comparison["average_rating_weighted"] - comparison["average_rating_price"]
    )

    return comparison

def summarize_policy_comparison(comparison: pd.DataFrame) -> pd.DataFrame:
    """Return a summary of the comparison between two policies."""

    Items_compared = len(comparison)
    Winners_changed = comparison["winner_changed"].sum()
    changed_items = comparison.loc[comparison["winner_changed"]]
    average_price_change = changed_items["price_change"].mean()
    average_delivery_days_change = changed_items["delivery_days_change"].mean()
    summary = pd.DataFrame({
        "Items_compared": [Items_compared], 
        "Winners_changed": [Winners_changed],
        "Winner_change_rate": [Winners_changed / Items_compared if Items_compared > 0 else 0],
        "Average_price_change": [average_price_change],
        "Average_delivery_days_change": [average_delivery_days_change]
    })
    return summary