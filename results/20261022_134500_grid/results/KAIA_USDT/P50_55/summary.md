# EMA Hourly Continuation — KAIA/USDT P50_55

**Symbol:** KAIA/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 446 |
| net_profit_factor | 0.1541 |
| net_win_rate | 0.3274 |
| gross_profit_factor | 0.8774 |
| gross_win_rate | 0.4372 |
| sharpe_ratio | -13.3844 |
| sortino_ratio | -5.6922 |
| max_drawdown | 0.9878 |
| cagr | -0.9586 |
| net_avg_win | 12.3280 |
| net_avg_loss | -38.9230 |
| avg_hold_time_bars | 2.4552 |
| exposure | 0.0905 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
