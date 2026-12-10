import pandas as pd
import pytest

from scripts.evaluate_policies import (
    compare_policy_winners,
    summarize_policy_comparison,
)
from smart_buy_box.features import build_offer_features, compute_bayesian_rating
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


def test_bayesian_rating_changes_buy_box_winner():
    eligible_offers = pd.DataFrame({
        "item_id": ["P001", "P001"],
        "offer_id": ["O001", "O002"],
        "item_price": [100, 100],
        "delivery_days": [2, 2],
        "average_rating": [5.0, 5.0],
        "review_count": [1, 100],
    })

    # Raw ratings tie, so the lower offer ID wins.
    baseline_offers = build_offer_features(eligible_offers)
    baseline_offers["weighted_score"] = calculate_weighted_score(baseline_offers)
    baseline_winners = select_weighted_winners(baseline_offers)

    # Change only the seller-rating feature and recompute the total.
    bayesian_offers = baseline_offers.copy()
    bayesian_offers["seller_rating_score"] = compute_bayesian_rating(
        bayesian_offers["average_rating"],
        bayesian_offers["review_count"],
        prior_rating=4.0,
        prior_weight=10.0,
    )
    bayesian_offers["weighted_score"] = calculate_weighted_score(bayesian_offers)
    bayesian_winners = select_weighted_winners(bayesian_offers)

    assert bayesian_offers["seller_rating_score"].tolist() == pytest.approx(
        [45 / 55, 540 / 550]
    )
    assert baseline_winners["offer_id"].tolist() == ["O001"]
    assert bayesian_winners["offer_id"].tolist() == ["O002"]
def test_summarize_policy_comparison_includes_zero_changes():
    comparison = pd.DataFrame({
        "winner_changed": [True, True, False],
        "price_change": [10, 0, 0],
        "delivery_days_change": [-4, 0, 0],
    })

    summary = summarize_policy_comparison(comparison)

    assert len(summary) == 1
    result = summary.iloc[0]
    assert result["Items_compared"] == 3
    assert result["Winners_changed"] == 2
    assert result["Winner_change_rate"] == pytest.approx(2 / 3)
    assert result["Average_price_change"] == pytest.approx(5.0)
    assert result["Average_delivery_days_change"] == pytest.approx(-2.0)


def test_summarize_policy_comparison_when_no_winners_change():
    comparison = pd.DataFrame({
        "winner_changed": [False, False],
        "price_change": [0, 0],
        "delivery_days_change": [0, 0],
    })

    result = summarize_policy_comparison(comparison).iloc[0]

    assert result["Items_compared"] == 2
    assert result["Winners_changed"] == 0
    assert result["Winner_change_rate"] == 0.0
    assert pd.isna(result["Average_price_change"])
    assert pd.isna(result["Average_delivery_days_change"])