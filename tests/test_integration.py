import pandas as pd

from smart_buy_box.eligibility import filter_eligible_offers
from smart_buy_box.repository import join_offers_with_sellers
from smart_buy_box.selection import select_buy_box_winners


def test_buy_box_selects_cheapest_in_stock_offer():
    sample_offers = pd.DataFrame({
        "offer_id": ["O001", "O003", "O002"],
        "item_id": ["P001", "P001", "P001"],
        "seller_id": ["S001", "S002", "S003"],
        "item_price": [90, 120, 110],
        "stock_quantity": [0, 8, 5],
    })
    sample_sellers = pd.DataFrame({
        "seller_id": ["S001", "S002", "S003"],
        "seller_name": ["Store A", "Store B", "Store C"],
    })

    joined_df = join_offers_with_sellers(sample_offers, sample_sellers)
    eligible_df = filter_eligible_offers(joined_df)
    selected_df = select_buy_box_winners(eligible_df)

    assert selected_df["offer_id"].tolist() == ["O002"]
    assert selected_df["seller_name"].tolist() == ["Store C"]