import asyncio
from ib_async import IB, util
from .contracts import get_active_futures
from .curve import YieldCurveBuilder

class GermanYieldCurvePipeline:
    def __init__(self, host='127.0.0.1', port=4001, client_id=1, callbacks=None):
        self.ib = IB()
        self.host = host
        self.port = port
        self.client_id = client_id

        self.contracts = {}
        self.tickers = {}

        self.builder = YieldCurveBuilder()

        # A list of functions to call when the curve is updated
        self.callbacks = callbacks if callbacks else []

        self._prices = {
            'Schatz': None,
            'Bobl': None,
            'Bund': None,
            'Buxl': None
        }

    def add_callback(self, callback):
        self.callbacks.append(callback)

    async def run(self):
        try:
            await self.ib.connectAsync(self.host, self.port, clientId=self.client_id)
            print("Connected to IBKR.")
        except Exception as e:
            print(f"Failed to connect to IBKR: {e}")
            return

        # Get active futures contracts
        self.contracts = get_active_futures()

        for name, contract in self.contracts.items():
            print(f"Qualifying contract for {name}: {contract.symbol} {contract.lastTradeDateOrContractMonth}")
            try:
                qualified_contracts = await self.ib.qualifyContractsAsync(contract)
                if not qualified_contracts:
                    print(f"Could not qualify {contract}")
                    continue
                self.contracts[name] = qualified_contracts[0]

                # Request market data
                # 221 = Mark Price
                ticker = self.ib.reqMktData(self.contracts[name], '221', False, False)
                self.tickers[name] = ticker
                ticker.updateEvent += self._on_ticker_update
            except Exception as e:
                print(f"Error qualifying or requesting data for {name}: {e}")

        print("Listening for market data...")
        try:
            while self.ib.isConnected():
                await asyncio.sleep(1)
        except asyncio.CancelledError:
            pass
        finally:
            self.ib.disconnect()

    def _on_ticker_update(self, ticker):
        """Callback when market data updates."""
        # Find which contract this ticker belongs to
        updated_name = None
        for name, t in self.tickers.items():
            if t == ticker:
                updated_name = name
                break

        if not updated_name:
            return

        # Extract the best price available
        # Prefer last price, then ask/bid midpoint, then mark price
        price = ticker.last
        if not price or price != price: # check for nan
            if ticker.bid and ticker.ask:
                price = (ticker.bid + ticker.ask) / 2
            elif ticker.mark:
                price = ticker.mark

        if price and price == price: # check for nan
            # Only trigger update if price has changed
            if self._prices[updated_name] != price:
                self._prices[updated_name] = price
                # print(f"Updated price for {updated_name}: {price}")
                self._update_curve()

    def _update_curve(self):
        # We need at least 3 prices to fit a Nelson Siegel curve reliably
        valid_prices = sum(1 for p in self._prices.values() if p is not None)
        if valid_prices >= 3:
            try:
                self.builder.update_prices(self._prices)

                # Notify callbacks
                for callback in self.callbacks:
                    try:
                        callback(self.builder, self._prices)
                    except Exception as e:
                        print(f"Callback error: {e}")
            except Exception as e:
                print(f"Failed to rebuild yield curve: {e}")

if __name__ == "__main__":
    def print_curve(builder, prices):
        print("\n--- Yield Curve Updated ---")
        print("Prices:", prices)
        for y in [1, 2, 5, 10, 20, 30]:
            rate = builder.get_yield(y)
            if rate is not None:
                print(f"{y}Y: {rate*100:.3f}%")
        print("---------------------------\n")

    pipeline = GermanYieldCurvePipeline(callbacks=[print_curve])

    # Run the event loop
    try:
        util.run(pipeline.run())
    except KeyboardInterrupt:
        print("Pipeline stopped.")
