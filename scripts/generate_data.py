from pathlib import Path
import csv


# Find the project folder containing the scripts folder.
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Match the folder name you created in VS Code.
DATA_DIR = PROJECT_ROOT / "Product data"


def write_csv(filename, columns, rows):
    """Write a list of rows to a CSV file."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    file_path = DATA_DIR / filename

    with file_path.open(
        mode="w",
        newline="",
        encoding="utf-8",
    ) as file:
        writer = csv.writer(file)
        writer.writerow(columns)
        writer.writerows(rows)

    print(f"Created {file_path.name}: {len(rows)} rows")


def main():
    products = [
        ("P001", "Samsung Phone", "Electronics"),
        ("P002", "Wireless Headphones", "Electronics"),
        ("P003", "Electric Kettle", "Home"),
    ]

    sellers = [
        ("S001", "Value Store", 4.0, 150),
        ("S002", "Express Retail", 4.8, 500),
        ("S003", "Budget Shop", 4.5, 80),
        ("S004", "Trusted Deals", 4.6, 300),
    ]

    offers = [
        # Samsung phone: cheapest offer has no stock.
        ("O001", "P001", "S001", 20000, 100, 5, 10),
        ("O002", "P001", "S002", 21000, 0, 2, 8),
        ("O003", "P001", "S003", 19000, 200, 3, 0),
        ("O004", "P001", "S004", 20500, 100, 4, 5),

        # Headphones: compare cheaper versus faster offers.
        ("O005", "P002", "S001", 2500, 100, 5, 12),
        ("O006", "P002", "S002", 2800, 0, 1, 6),
        ("O007", "P002", "S004", 2600, 50, 3, 9),

        # Kettle: no offers currently have stock.
        ("O008", "P003", "S001", 1500, 50, 4, 0),
        ("O009", "P003", "S003", 1400, 100, 6, 0),
    ]

    write_csv(
        "products.csv",
        ["product_id", "title", "category"],
        products,
    )

    write_csv(
        "sellers.csv",
        [
            "seller_id",
            "seller_name",
            "average_rating",
            "review_count",
        ],
        sellers,
    )

    write_csv(
        "offers.csv",
        [
            "offer_id",
            "product_id",
            "seller_id",
            "item_price",
            "shipping_fee",
            "delivery_days",
            "stock",
        ],
        offers,
    )


if __name__ == "__main__":
    main()