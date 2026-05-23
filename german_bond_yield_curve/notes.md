# Notes

- **CTD Proxy**: Currently, we are using the Eurex standardized 6% notional coupon on futures to proxy the yield. This is an approximation as calculating exact CTD requires the cash basket of Bundesanleihen.
- **Rollovers**: The rollover threshold is set to 14 days before the start of the delivery month (March, June, September, December) to ensure liquidity.
- **Extensibility**: To transition to real cash bonds, `curve.py` could be updated to parse actual bond attributes (coupon, maturity) and use `FixedRateBondHelper` with actual cash prices.
