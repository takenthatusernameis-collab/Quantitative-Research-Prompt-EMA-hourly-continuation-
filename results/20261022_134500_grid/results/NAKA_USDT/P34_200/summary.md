# EMA Hourly Continuation — NAKA/USDT P34_200

**Symbol:** NAKA/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 165 |
| net_profit_factor | 0.8645 |
| net_win_rate | 0.5333 |
| gross_profit_factor | 1.2130 |
| gross_win_rate | 0.5455 |
| sharpe_ratio | -0.8126 |
| sortino_ratio | -0.2022 |
| max_drawdown | 0.2547 |
| cagr | -0.0911 |
| net_avg_win | 88.8673 |
| net_avg_loss | -117.4831 |
| avg_hold_time_bars | 38.2242 |
| exposure | 0.5256 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
