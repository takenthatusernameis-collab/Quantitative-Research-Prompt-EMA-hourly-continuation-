# EMA Hourly Continuation — C98/USDT P12_100

**Symbol:** C98/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 337 |
| net_profit_factor | 0.5333 |
| net_win_rate | 0.4481 |
| gross_profit_factor | 0.7945 |
| gross_win_rate | 0.4570 |
| sharpe_ratio | -4.3570 |
| sortino_ratio | -1.5188 |
| max_drawdown | 0.6396 |
| cagr | -0.5174 |
| net_avg_win | 47.7770 |
| net_avg_loss | -72.7338 |
| avg_hold_time_bars | 21.4125 |
| exposure | 0.6013 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
