# EMA Hourly Continuation — GOAT/USDT P50_200

**Symbol:** GOAT/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 205 |
| net_profit_factor | 0.6590 |
| net_win_rate | 0.4780 |
| gross_profit_factor | 0.9180 |
| gross_win_rate | 0.4829 |
| sharpe_ratio | -2.4295 |
| sortino_ratio | -0.6638 |
| max_drawdown | 0.3921 |
| cagr | -0.2686 |
| net_avg_win | 69.1807 |
| net_avg_loss | -96.1495 |
| avg_hold_time_bars | 24.6439 |
| exposure | 0.4176 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
