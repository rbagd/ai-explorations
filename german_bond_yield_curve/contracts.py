import datetime
from ib_async import Future

# Symbol mappings for Eurex German Bond Futures
# Schatz (2Y) -> GBS
# Bobl (5Y) -> GBM
# Bund (10Y) -> GBL
# Buxl (30Y) -> GBX
SYMBOLS = {
    'Schatz': 'GBS',
    'Bobl': 'GBM',
    'Bund': 'GBL',
    'Buxl': 'GBX'
}

MATURITIES = {
    'Schatz': 2,
    'Bobl': 5,
    'Bund': 10,
    'Buxl': 30
}

def get_delivery_months(year: int):
    """Eurex delivery months: March (03), June (06), September (09), December (12)"""
    return [
        datetime.date(year, 3, 1),
        datetime.date(year, 6, 1),
        datetime.date(year, 9, 1),
        datetime.date(year, 12, 1)
    ]

def get_active_contract_month(current_date: datetime.date = None, days_to_roll: int = 14) -> str:
    """
    Determine the active contract YYYYMM based on current date.
    Rolls to the next contract `days_to_roll` days before the start of the delivery month.
    """
    if current_date is None:
        current_date = datetime.date.today()

    year = current_date.year
    months = get_delivery_months(year) + get_delivery_months(year + 1)

    for delivery_month in months:
        roll_date = delivery_month - datetime.timedelta(days=days_to_roll)
        if current_date < roll_date:
            return delivery_month.strftime("%Y%m")

    # Fallback, should not be reached due to next year's months
    return months[-1].strftime("%Y%m")

def get_active_futures(current_date: datetime.date = None, days_to_roll: int = 14) -> dict:
    """
    Returns a dictionary of active Future contracts for the German bond curve.
    """
    active_month = get_active_contract_month(current_date, days_to_roll)

    contracts = {}
    for name, symbol in SYMBOLS.items():
        contract = Future(symbol, active_month, 'EUREX')
        contracts[name] = contract

    return contracts

if __name__ == "__main__":
    today = datetime.date.today()
    print(f"Today's date: {today}")
    print(f"Active contract month: {get_active_contract_month(today)}")
    contracts = get_active_futures(today)
    for name, contract in contracts.items():
        print(f"{name}: {contract.symbol} {contract.lastTradeDateOrContractMonth} {contract.exchange}")
