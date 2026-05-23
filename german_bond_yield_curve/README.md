# German Bond Yield Curve Pipeline

This project implements an automated, continuous data pipeline to construct a German Bond Yield Curve (Nelson-Siegel method) using Eurex Bond Futures data fetched from Interactive Brokers (IBKR) via `ib_async` and fitted using `QuantLib`.

## Features
- **Futures Tracking:** Automatically determines the active front-month Eurex futures (Schatz, Bobl, Bund, Buxl).
- **Rollover Logic:** Automatically rolls to the next active contract 14 days before the start of the delivery month.
- **Continuous Market Data:** Uses an async event loop to subscribe to live price updates.
- **QuantLib Integration:** Models futures as synthetic bonds (6% Eurex notional coupon) and fits a Nelson-Siegel discount curve on the fly.
- **Callback System:** Fires user-defined callbacks passing the updated yield curve object whenever prices change.

## Requirements
- Python 3.9+
- `ib_async`
- `QuantLib`
- `pandas`, `numpy`, `scipy`
- An active IBKR TWS or IB Gateway running locally (default: `127.0.0.1:4001`).

## Setup

1. Install dependencies:
   ```bash
   pip install ib_async QuantLib pandas numpy scipy
   ```
2. Make sure your IBKR Gateway or TWS is running and API access is enabled.
3. Configure the `host` and `port` in `german_bond_yield_curve/main.py` if different from defaults.

## Usage

Run the main pipeline script:

```bash
python -m german_bond_yield_curve.main
```

You can define your own callback logic in `main.py` (see `my_curve_callback`) to save the curve to a database, send alerts, or visualize the data.
