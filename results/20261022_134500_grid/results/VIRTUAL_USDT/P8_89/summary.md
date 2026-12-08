# EMA Hourly Continuation — VIRTUAL/USDT P8_89

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 416 |
| net_profit_factor | 0.6875 |
| net_win_rate | 0.4904 |
| gross_profit_factor | 0.9959 |
| gross_win_rate | 0.5000 |
| sharpe_ratio | -3.1700 |
| sortino_ratio | -1.2277 |
| max_drawdown | 0.5819 |
| cagr | -0.4424 |
| net_avg_win | 59.7072 |
| net_avg_loss | -83.5715 |
| avg_hold_time_bars | 18.2885 |
| exposure | 0.6288 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
