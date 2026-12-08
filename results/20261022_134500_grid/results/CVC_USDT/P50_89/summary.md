# EMA Hourly Continuation — CVC/USDT P50_89

**Symbol:** CVC/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 281 |
| net_profit_factor | 0.5050 |
| net_win_rate | 0.4804 |
| gross_profit_factor | 0.9703 |
| gross_win_rate | 0.4875 |
| sharpe_ratio | -4.8424 |
| sortino_ratio | -1.5596 |
| max_drawdown | 0.6605 |
| cagr | -0.5311 |
| net_avg_win | 48.7968 |
| net_avg_loss | -89.3404 |
| avg_hold_time_bars | 8.0498 |
| exposure | 0.1885 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
