# Smart Buy Box

A Python application that selects a featured seller offer by
balancing total price, delivery speed, and seller reputation.

## Business Problem

Multiple sellers can offer the same product at different prices,
with different delivery times and service quality.

Selecting only the cheapest offer may overlook faster delivery
or a more reliable seller.

This project explores a transparent selection rule that considers
these trade-offs and explains why an offer wins.

## Project Objectives

- Filter out offers that are unavailable or ineligible.
- Calculate total price, including shipping.
- Compare price, delivery speed, and seller reputation.
- Rank eligible offers and explain the selected winner.
- Compare the proposed rule with a cheapest-offer baseline.
- Provide an interactive demo and an API.

## Planned Selection Approach

The application will support two policies:

| Policy | Selection rule |
|---|---|
| Cheapest eligible offer | Lowest item price plus shipping |
| Balanced ranking | Weighted price, delivery, and rating scores |

The balanced ranking will use:

Final score = price weight × price score
            + delivery weight × delivery score
            + rating weight × rating score

Weights and scoring formulas will be documented as the
implementation develops.

## Dataset

The first version will use synthetic data representing products,
sellers, and competing offers.

Planned fields include:

- Product ID and offer ID
- Seller ID
- Item price and shipping fee
- Estimated delivery days
- Seller rating and review count
- Available stock

Synthetic data will support reproducible examples and edge cases.
Results will describe selection behavior under these assumptions,
rather than establish real customer preferences.

## Planned Technology Stack

- Python and Pandas for data preparation and ranking
- FastAPI for the offer-selection API
- Streamlit for the interactive application
- pytest for automated tests
- Docker for packaging

## Evaluation Plan

Compare the balanced rule with the cheapest-offer baseline using:

- How often the selected seller changes
- Difference in selected total price
- Difference in estimated delivery time
- Difference in adjusted seller rating
- Distribution of selections across sellers
- API response time

Purchase conversion and customer satisfaction improvements would
require real user experiments.

## Project Status

- [x] Set up the project folder
- [ ] Create synthetic product, seller, and offer data
- [ ] Implement eligibility filtering
- [ ] Implement the cheapest-offer baseline
- [ ] Implement balanced ranking and explanations
- [ ] Add automated tests
- [ ] Compare selection policies
- [ ] Build the FastAPI endpoint
- [ ] Build the Streamlit interface
- [ ] Package the application with Docker

## Setup and Usage

Installation and run instructions will be added when the first
working version is available.

## Future Extension

Explore a delivery-risk prediction model using historical order
data and investigate how its predictions could inform ranking.

## Limitations

The initial version uses a rule-based score with manually chosen
weights. It does not learn customer preferences.

Synthetic evaluation does not demonstrate real-world conversion
lift or production performance.
