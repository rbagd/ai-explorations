import QuantLib as ql
import datetime
from .contracts import MATURITIES

class YieldCurveBuilder:
    def __init__(self, calculation_date=None):
        if calculation_date is None:
            calculation_date = datetime.date.today()

        self.calc_date = ql.Date(calculation_date.day, calculation_date.month, calculation_date.year)
        ql.Settings.instance().evaluationDate = self.calc_date

        # Market conventions
        self.calendar = ql.TARGET()
        self.day_counter = ql.ActualActual(ql.ActualActual.ISMA)
        self.settlement_days = 2

        # Nelson-Siegel setup
        self.fitting_method = ql.NelsonSiegelFitting()
        self.bonds_helpers = []
        self.prices = {} # Store prices

        self.curve = None

    def update_prices(self, price_dict):
        """
        Update prices and recalculate the yield curve.
        price_dict: dict of {'Schatz': 105.00, 'Bobl': 115.00, ...}
        """
        self.prices.update(price_dict)
        self._build_curve()

    def _build_curve(self):
        self.bonds_helpers = []

        if not self.prices:
            return

        for name, price in self.prices.items():
            if price is None or price <= 0:
                continue

            maturity_years = MATURITIES.get(name)
            if not maturity_years:
                continue

            # Create a FixedRateBondHelper for each synthetic bond
            maturity_date = self.calendar.advance(self.calc_date, maturity_years, ql.Years)
            schedule = ql.Schedule(
                self.calc_date, maturity_date, ql.Period(ql.Annual),
                self.calendar, ql.Unadjusted, ql.Unadjusted,
                ql.DateGeneration.Backward, False
            )

            clean_price_quote = ql.QuoteHandle(ql.SimpleQuote(price))

            helper = ql.FixedRateBondHelper(
                clean_price_quote,
                self.settlement_days,
                100.0,
                schedule,
                [0.06], # 6% coupon
                self.day_counter,
                ql.Unadjusted
            )
            self.bonds_helpers.append(helper)

        if len(self.bonds_helpers) >= 3: # Nelson Siegel needs enough points
            self.curve = ql.FittedBondDiscountCurve(
                self.settlement_days,
                self.calendar,
                self.bonds_helpers,
                self.day_counter,
                self.fitting_method
            )

    def get_yield(self, years):
        """Get the zero yield for a given maturity in years from the fitted curve"""
        if not self.curve:
            return None

        date = self.calendar.advance(self.calc_date, years, ql.Years)

        # Ensure we don't query past the max curve date
        if date > self.curve.maxDate():
            date = self.curve.maxDate()

        # return zero rate compounded annually
        zero_rate = self.curve.zeroRate(date, self.day_counter, ql.Compounded, ql.Annual).rate()
        return zero_rate

    def get_discount_factor(self, years):
        if not self.curve:
            return None
        return self.curve.discount(years)

if __name__ == "__main__":
    builder = YieldCurveBuilder()

    # Mock prices for German futures (synthetics with 6% coupon)
    mock_prices = {
        'Schatz': 105.00,  # 2Y
        'Bobl': 115.00,    # 5Y
        'Bund': 130.00,    # 10Y
        'Buxl': 160.00     # 30Y
    }

    builder.update_prices(mock_prices)

    print("Fitted Yield Curve Rates (Nelson-Siegel):")
    for y in [1, 2, 5, 10, 20, 30]:
        rate = builder.get_yield(y)
        if rate is not None:
            print(f"{y}Y: {rate*100:.3f}%")
