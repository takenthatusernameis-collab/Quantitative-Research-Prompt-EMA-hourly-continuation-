# EMA Hourly Continuation — PEAQ/USDT P12_20

**Symbol:** PEAQ/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 748 |
| net_profit_factor | 0.4210 |
| net_win_rate | 0.4318 |
| gross_profit_factor | 0.8582 |
| gross_win_rate | 0.4519 |
| sharpe_ratio | -10.6853 |
| sortino_ratio | -5.5727 |
| max_drawdown | 0.9804 |
| cagr | -0.9403 |
| net_avg_win | 22.0360 |
| net_avg_loss | -39.7813 |
| avg_hold_time_bars | 2.7152 |
| exposure | 0.1693 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
