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