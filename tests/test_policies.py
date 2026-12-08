import pandas as pd
import pytest

from scripts.evaluate_policies import compare_policy_winners
from smart_buy_box.features import build_offer_features
from smart_buy_box.policies import calculate_weighted_score
from smart_buy_box.selection import (
    select_buy_box_winners,
    select_weighted_winners,
)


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


def test_weighted_policy_changes_winner_and_reports_tradeoffs():
    eligible_offers = pd.DataFrame({
        "offer_id": ["O001", "O002", "O003"],
        "item_id": ["P001", "P001", "P001"],
        "item_price": [100, 110, 120],
        "delivery_days": [6, 2, 4],
        "average_rating": [4.0, 4.75, 4.5],
    })

    price_winners = select_buy_box_winners(eligible_offers)

    scored_offers = build_offer_features(eligible_offers)
    scored_offers["weighted_score"] = calculate_weighted_score(scored_offers)
    weighted_winners = select_weighted_winners(scored_offers)

    comparison = compare_policy_winners(price_winners, weighted_winners)

    assert len(comparison) == 1
    result = comparison.iloc[0]
    assert result["item_id"] == "P001"
    assert result["offer_id_price"] == "O001"
    assert result["offer_id_weighted"] == "O002"
    assert result["winner_changed"]
    assert result["price_change"] == 10
    assert result["delivery_days_change"] == -4
    assert result["rating_change"] == pytest.approx(0.75)