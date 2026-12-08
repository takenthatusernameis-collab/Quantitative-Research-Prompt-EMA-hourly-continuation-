# EMA Hourly Continuation — C98/USDT P8_89

**Symbol:** C98/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 373 |
| net_profit_factor | 0.5505 |
| net_win_rate | 0.4450 |
| gross_profit_factor | 0.8262 |
| gross_win_rate | 0.4504 |
| sharpe_ratio | -4.7959 |
| sortino_ratio | -1.7709 |
| max_drawdown | 0.6994 |
| cagr | -0.5667 |
| net_avg_win | 50.3198 |
| net_avg_loss | -73.2990 |
| avg_hold_time_bars | 21.7239 |
| exposure | 0.6753 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
