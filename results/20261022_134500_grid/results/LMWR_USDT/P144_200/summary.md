# EMA Hourly Continuation — LMWR/USDT P144_200

**Symbol:** LMWR/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 281 |
| net_profit_factor | 0.4106 |
| net_win_rate | 0.3950 |
| gross_profit_factor | 0.6800 |
| gross_win_rate | 0.4057 |
| sharpe_ratio | -6.4427 |
| sortino_ratio | -2.0597 |
| max_drawdown | 0.7633 |
| cagr | -0.6387 |
| net_avg_win | 47.1912 |
| net_avg_loss | -75.0484 |
| avg_hold_time_bars | 7.4769 |
| exposure | 0.1751 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
