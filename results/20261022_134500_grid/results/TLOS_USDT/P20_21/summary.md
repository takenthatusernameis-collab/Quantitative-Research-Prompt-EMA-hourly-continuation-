# EMA Hourly Continuation — TLOS/USDT P20_21

**Symbol:** TLOS/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 493 |
| net_profit_factor | 0.1055 |
| net_win_rate | 0.2049 |
| gross_profit_factor | 0.6453 |
| gross_win_rate | 0.2982 |
| sharpe_ratio | -19.6575 |
| sortino_ratio | -10.4955 |
| max_drawdown | 0.9997 |
| cagr | -0.9976 |
| net_avg_win | 11.6782 |
| net_avg_loss | -28.5126 |
| avg_hold_time_bars | 2.1156 |
| exposure | 0.0869 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
