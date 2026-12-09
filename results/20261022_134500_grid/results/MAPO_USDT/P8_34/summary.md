# EMA Hourly Continuation — MAPO/USDT P8_34

**Symbol:** MAPO/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 443 |
| net_profit_factor | 0.1918 |
| net_win_rate | 0.3363 |
| gross_profit_factor | 0.7879 |
| gross_win_rate | 0.4063 |
| sharpe_ratio | -12.8590 |
| sortino_ratio | -5.4246 |
| max_drawdown | 0.9829 |
| cagr | -0.9476 |
| net_avg_win | 15.6434 |
| net_avg_loss | -41.3430 |
| avg_hold_time_bars | 15.6321 |
| exposure | 0.5771 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
