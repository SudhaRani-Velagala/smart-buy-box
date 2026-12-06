import pandas as pd
import pytest

from src.smart_buy_box.repository import join_offers_with_sellers


@pytest.fixture
def sample_offers():
    return pd.DataFrame({
        "offer_id": ["O001", "O002"],
        "seller_id": ["S001", "S001"],
        "item_price": [100, 120],
    })


@pytest.fixture
def sample_sellers():
    return pd.DataFrame({
        "seller_id": ["S001"],
        "seller_name": ["Test Store"],
        "average_rating": [4.5],
        "review_count": [10],
    })

def test_join_offers_with_sellers(sample_offers, sample_sellers):
    result = join_offers_with_sellers(sample_offers, sample_sellers)

    # Check if the result has the expected shape
    assert len(result) == 2

    # Check if the seller_name and average_rating are correctly merged
    assert (result['offer_id'].to_list() == ["O001", "O002"])
    assert (result['seller_name'].to_list() == ["Test Store", "Test Store"])
    assert (result['average_rating'].to_list() == [4.5, 4.5])
    assert "_merge" not in result.columns  # Ensure '_merge' column is dropped  

def test_join_rejects_missing_seller(sample_offers, sample_sellers):
    # Introduce a seller ID that is absent from sample_sellers.
    sample_offers.loc[1, "seller_id"] = "S999"

    with pytest.raises(
        ValueError,
        match="The join did not result in a valid merge",
    ):
        join_offers_with_sellers(sample_offers, sample_sellers)

def test_join_rejects_duplicate_sellers(sample_offers, sample_sellers):

    duplicate_sellers= pd.concat([sample_sellers, sample_sellers], ignore_index=True)

    with pytest.raises((pd.errors.MergeError), match="Merge keys are not unique"):
        join_offers_with_sellers(sample_offers, duplicate_sellers)