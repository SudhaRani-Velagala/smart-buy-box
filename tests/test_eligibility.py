import pandas as pd

from smart_buy_box.eligibility import filter_eligible_offers


def test_filter_excludes_out_of_stock_offers():
    offers = pd.DataFrame({
        "offer_id": ["O001", "O002"],
        "stock_quantity": [0, 5],
    })
    print("\n1. Input created by the test")
    print(offers.to_string(index=False))

    print("\n2. Calling the filter")
    eligible = filter_eligible_offers(offers)

    print("\n3. Output returned by the filter")
    print(eligible.to_string(index=False))

    actual_ids = eligible["offer_id"].tolist()
    print("\n4. Offer IDs returned:", actual_ids)
    assert actual_ids == ["O002"]