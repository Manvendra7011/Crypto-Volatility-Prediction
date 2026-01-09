import pandas as pd
import numpy as np


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Perform feature engineering for cryptocurrency volatility prediction.

    Parameters
    ----------
    df : pd.DataFrame
        Raw cryptocurrency OHLC data with columns:
        crypto_name, date, open, high, low, close, volume, marketCap

    Returns
    -------
    pd.DataFrame
        DataFrame with engineered features and cleaned rows
    """

    df = df.copy()

    # Ensure correct data types and ordering
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values(["crypto_name", "date"])

    # Daily return
    df["daily_return"] = (df["close"] - df["open"]) / df["open"]

    # Handle division-by-zero cases
    df.replace([np.inf, -np.inf], np.nan, inplace=True)

    # Rolling volatility (14-day) per crypto
    df["volatility"] = (
        df.groupby("crypto_name")["daily_return"]
          .rolling(window=14)
          .std()
          .reset_index(level=0, drop=True)
    )

    # Rolling mean of daily return (7-day)
    df["rolling_mean"] = (
        df.groupby("crypto_name")["daily_return"]
          .rolling(window=7)
          .mean()
          .reset_index(level=0, drop=True)
    )

    # High–Low price range
    df["high_low_range"] = df["high"] - df["low"]

    # Lagged volatility (previous day)
    df["lagged_volatility"] = (
        df.groupby("crypto_name")["volatility"]
          .shift(1)
    )

    # Drop rows with NaNs created by rolling/lag features
    df.dropna(inplace=True)

    return df
