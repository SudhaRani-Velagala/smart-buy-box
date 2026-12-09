import pandas as pd

from scripts.evaluate_policies import compare_policy_winners
from smart_buy_box.eligibility import filter_eligible_offers
from smart_buy_box.features import build_offer_features, compute_bayesian_rating
from smart_buy_box.policies import calculate_weighted_score
from smart_buy_box.selection import (
    select_buy_box_winners,
    select_weighted_winners,
)


def load_csv(filepath):
    """Load a CSV file into a pandas DataFrame."""
    return pd.read_csv(filepath)


def join_offers_with_sellers(offers, sellers):
    """Join offers to sellers and require a seller match for every offer."""
    merged_df = pd.merge(
        offers,
        sellers,
        on="seller_id",
        how="left",
        validate="many_to_one",
        indicator=True,
    )

    if merged_df["_merge"].eq("both").all():
        return merged_df.drop(columns=["_merge"])

    raise ValueError(
        "The join did not result in a valid merge. "
        "Check the 'seller_id' values in both DataFrames."
    )


def main():
    # Standardize the offers CSV headers for the rest of the pipeline.
    offers = load_csv("Product data/offers.csv").rename(
        columns={
            "stock": "stock_quantity",
            "product_id": "item_id",
        }
    )
    sellers = load_csv("Product data/sellers.csv")

    joined_df = join_offers_with_sellers(offers, sellers)

    print("Offers columns:", offers.columns.tolist())
    print("Sellers columns:", sellers.columns.tolist())
    print("Joined columns:", joined_df.columns.tolist())

    eligible_offers = filter_eligible_offers(joined_df)

    # Price-only policy.
    price_winners = select_buy_box_winners(eligible_offers)

    # Weighted policy using the raw seller rating.
    scored_offers = build_offer_features(eligible_offers)
    scored_offers["weighted_score"] = calculate_weighted_score(scored_offers)
    weighted_winners = select_weighted_winners(scored_offers)

    print("\nPrice-only winners")
    print(price_winners[["item_id", "offer_id", "item_price"]].head())

    print("\nWeighted winners using raw seller ratings")
    print(weighted_winners[["item_id", "offer_id", "weighted_score"]].head())

    comparison = compare_policy_winners(price_winners, weighted_winners)

    print("\nPrice-only vs. weighted policy")
    print(comparison.head().to_string(index=False))
    print(f"Items compared: {len(comparison)}")
    print(f"Items with a different winner: {comparison['winner_changed'].sum()}")

    # Use a copy so both rating policies can be compared on the same offers.
    bayesian_offers = scored_offers.copy()
    ratings = bayesian_offers["average_rating"]
    review_counts = bayesian_offers["review_count"]
    has_rating_and_count = ratings.notna() & review_counts.notna()

    # Adjust the rating score for rows with both inputs.
    bayesian_offers.loc[has_rating_and_count, "seller_rating_score"] = (
        compute_bayesian_rating(
            ratings.loc[has_rating_and_count],
            review_counts.loc[has_rating_and_count],
        )
    )

    bayesian_offers["weighted_score"] = calculate_weighted_score(bayesian_offers)
    bayesian_winners = select_weighted_winners(bayesian_offers)

    rating_comparison = compare_policy_winners(
        weighted_winners,
        bayesian_winners,
    ).rename(
        columns={
            "offer_id_price": "raw_rating_winner",
            "offer_id_weighted": "bayesian_rating_winner",
        }
    )

    winner_columns = [
        "item_id",
        "raw_rating_winner",
        "bayesian_rating_winner",
        "winner_changed",
    ]
    print("\nRaw vs. Bayesian rating winners")
    print(rating_comparison[winner_columns].head().to_string(index=False))
    print(f"Items compared: {len(rating_comparison)}")
    print(
        "Items with a different winner: "
        f"{rating_comparison['winner_changed'].sum()}"
    )


if __name__ == "__main__":
    main()