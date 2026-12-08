# EMA Hourly Continuation — ALICE/USDT P50_55

**Symbol:** ALICE/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 476 |
| net_profit_factor | 0.2503 |
| net_win_rate | 0.3634 |
| gross_profit_factor | 0.8288 |
| gross_win_rate | 0.4475 |
| sharpe_ratio | -11.8886 |
| sortino_ratio | -5.1232 |
| max_drawdown | 0.9742 |
| cagr | -0.9307 |
| net_avg_win | 18.7968 |
| net_avg_loss | -42.8826 |
| avg_hold_time_bars | 2.2458 |
| exposure | 0.0891 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
