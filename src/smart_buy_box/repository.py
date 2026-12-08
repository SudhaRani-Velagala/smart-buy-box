import pandas as pd
from smart_buy_box.eligibility import filter_eligible_offers
from smart_buy_box.features import build_offer_features
from smart_buy_box.policies import calculate_weighted_score
from smart_buy_box.selection import (
    select_buy_box_winners,
    select_weighted_winners,
)
from scripts.evaluate_policies import compare_policy_winners

def load_csv(filepath):
    """Load a CSV file into a pandas DataFrame."""
    return pd.read_csv(filepath)

def join_offers_with_sellers(offers, sellers):
    """Join offers DataFrame with sellers DataFrame on 'seller_id'."""
    merged_df = pd.merge(offers, sellers, on='seller_id', how='left', validate="many_to_one", indicator=True)
    if merged_df['_merge'].isin(['both']).all():
        return merged_df.drop(columns=['_merge'])
    else:
        raise ValueError("The join did not result in a valid merge. Check the 'seller_id' values in both DataFrames.")

def main():
    offers=load_csv("Product data/offers.csv")
    print(offers.head(5))
    print(len(offers))
   
   
    sellers=load_csv("Product data/sellers.csv")
    print(sellers.head(5))
    print(len(sellers))

    joined_df = join_offers_with_sellers(offers, sellers)
    eligible_offers = filter_eligible_offers(joined_df)

    # Baseline: choose the cheapest eligible offer per item.
    price_winners = select_buy_box_winners(eligible_offers)

    # Weighted policy: build the features, score the offers, then select winners.
    scored_offers = build_offer_features(eligible_offers)
    scored_offers["weighted_score"] = calculate_weighted_score(scored_offers)
    weighted_winners = select_weighted_winners(scored_offers)

    

    print("\nPrice-only winners")
    print(price_winners[["item_id", "offer_id", "item_price"]].head())

    print("\nWeighted winners")
    print(weighted_winners[["item_id", "offer_id", "weighted_score"]].head())

    # Compare the winners from both policies
    comparison = compare_policy_winners(price_winners, weighted_winners)
    
if __name__ == "__main__":
    main()