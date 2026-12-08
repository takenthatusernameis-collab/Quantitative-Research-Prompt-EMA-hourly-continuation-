# EMA Hourly Continuation — MAVIA/USDT P8_26

**Symbol:** MAVIA/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 927 |
| net_profit_factor | 0.3795 |
| net_win_rate | 0.4099 |
| gross_profit_factor | 0.7261 |
| gross_win_rate | 0.4358 |
| sharpe_ratio | -11.8771 |
| sortino_ratio | -6.8941 |
| max_drawdown | 0.9912 |
| cagr | -0.9680 |
| net_avg_win | 15.9490 |
| net_avg_loss | -29.1976 |
| avg_hold_time_bars | 4.0054 |
| exposure | 0.3094 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
