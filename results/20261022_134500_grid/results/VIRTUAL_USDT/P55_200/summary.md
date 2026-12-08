# EMA Hourly Continuation — VIRTUAL/USDT P55_200

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 193 |
| net_profit_factor | 0.9426 |
| net_win_rate | 0.5699 |
| gross_profit_factor | 1.3500 |
| gross_win_rate | 0.5803 |
| sharpe_ratio | -0.2520 |
| sortino_ratio | -0.0674 |
| max_drawdown | 0.1929 |
| cagr | -0.0366 |
| net_avg_win | 74.9518 |
| net_avg_loss | -105.3850 |
| avg_hold_time_bars | 23.2487 |
| exposure | 0.3709 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
