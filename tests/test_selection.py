import pandas as pd
from smart_buy_box.selection import select_buy_box_winners

def test_select_buy_box_winners():
    offers = pd.DataFrame({
        "offer_id": ["O003", "O002"],
        "item_id": ["P001", "P001"],
        "item_price": [110, 110]
    })
    print("\n1. Input created by the test")
    print(offers.to_string(index=False))

    print("\n2. Calling the selection function")
    winners = select_buy_box_winners(offers)

    print("\n3. Output returned by the selection function")
    print(winners.to_string(index=False))

    actual_winners = winners.set_index("item_id")["offer_id"].to_dict()
    assert actual_winners == { "P001": "O002"}
    assert len(winners) == 1
