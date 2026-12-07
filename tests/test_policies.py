import pandas as pd
import pytest
from smart_buy_box.features import build_offer_features
from smart_buy_box.policies import calculate_weighted_score

def test_calculate_weighted_score():
    eligible_offers = pd.DataFrame({
        "offer_id": ["O001", "O002", "O003"],
        "item_id": ["P001", "P001", "P001"],
        "item_price": [100, 110, 120],
        "stock_quantity": [5, 8, 3],
        "delivery_days": [6, 2, 4],
    "average_rating": [4.0, 4.75, 4.5],
})

    scored_offers = build_offer_features(eligible_offers)
    scored_offers["weighted_score"] = calculate_weighted_score(scored_offers)

    print(scored_offers.round(2).to_string(index=False))

    assert scored_offers["weighted_score"].tolist() == pytest.approx(
        [0.66, 0.74, 0.33]
    )