import pandas as pd
from smart_buy_box.eligibility import filter_eligible_offers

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
    print(joined_df.head(5))
    print(len(joined_df))

    eligible_offers = filter_eligible_offers(joined_df)
    print(eligible_offers.head())
if __name__ == "__main__":
    main()