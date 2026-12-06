import pandas as pd


def filter_eligible_offers(joined_df: pd.DataFrame) -> pd.DataFrame:
    """Return offers with at least one unit in stock."""
    in_stock = joined_df["stock_quantity"] > 0
    return joined_df.loc[in_stock].copy()