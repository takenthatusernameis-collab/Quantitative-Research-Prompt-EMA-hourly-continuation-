# EMA Hourly Continuation — MAPO/USDT P34_144

**Symbol:** MAPO/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 231 |
| net_profit_factor | 0.3924 |
| net_win_rate | 0.3896 |
| gross_profit_factor | 0.7139 |
| gross_win_rate | 0.4113 |
| sharpe_ratio | -5.7055 |
| sortino_ratio | -1.6559 |
| max_drawdown | 0.6930 |
| cagr | -0.5537 |
| net_avg_win | 48.0044 |
| net_avg_loss | -78.0781 |
| avg_hold_time_bars | 21.1429 |
| exposure | 0.4070 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
