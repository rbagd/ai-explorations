import sys
import logging
from ib_async import util
from .pipeline import GermanYieldCurvePipeline

# Setup basic logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger(__name__)

def my_curve_callback(builder, prices):
    """
    User-defined callback executed whenever the curve is updated.
    """
    logger.info("Yield curve updated with new market data.")
    logger.info(f"Current Prices: {prices}")

    # Example: print key rates
    rates = {}
    for y in [1, 2, 5, 10, 20, 30]:
        rate = builder.get_yield(y)
        if rate is not None:
            rates[y] = f"{rate*100:.3f}%"

    logger.info(f"Fitted Key Rates: {rates}")
    logger.info("-" * 40)

def main():
    logger.info("Starting German Bond Yield Curve Pipeline...")

    # Initialize the pipeline
    # Note: TWS usually runs on port 7496, IB Gateway on 4001 or 4002.
    # We use 4001 as default for IB Gateway. Change as needed.
    pipeline = GermanYieldCurvePipeline(
        host='127.0.0.1',
        port=4001,
        client_id=1,
        callbacks=[my_curve_callback]
    )

    # Block and run the event loop indefinitely
    try:
        util.run(pipeline.run())
    except KeyboardInterrupt:
        logger.info("Pipeline stopped by user.")
    except Exception as e:
        logger.error(f"Pipeline crashed: {e}")

if __name__ == "__main__":
    main()
