# EMA Hourly Continuation — ORAI/USDT P21_26

**Symbol:** ORAI/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 680 |
| net_profit_factor | 0.2966 |
| net_win_rate | 0.3735 |
| gross_profit_factor | 0.7507 |
| gross_win_rate | 0.3985 |
| sharpe_ratio | -13.0093 |
| sortino_ratio | -6.5523 |
| max_drawdown | 0.9910 |
| cagr | -0.9679 |
| net_avg_win | 16.4493 |
| net_avg_loss | -33.0706 |
| avg_hold_time_bars | 2.3029 |
| exposure | 0.1305 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
