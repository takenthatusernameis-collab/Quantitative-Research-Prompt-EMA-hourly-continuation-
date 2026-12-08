# EMA Hourly Continuation — POND/USDT P20_55

**Symbol:** POND/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 596 |
| net_profit_factor | 0.3518 |
| net_win_rate | 0.3557 |
| gross_profit_factor | 0.6424 |
| gross_win_rate | 0.3658 |
| sharpe_ratio | -10.5933 |
| sortino_ratio | -4.9250 |
| max_drawdown | 0.9645 |
| cagr | -0.9101 |
| net_avg_win | 24.6535 |
| net_avg_loss | -38.6922 |
| avg_hold_time_bars | 5.4547 |
| exposure | 0.2709 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
