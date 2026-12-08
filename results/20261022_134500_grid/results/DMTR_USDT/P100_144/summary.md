# EMA Hourly Continuation — DMTR/USDT P100_144

**Symbol:** DMTR/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 224 |
| net_profit_factor | 0.4661 |
| net_win_rate | 0.4554 |
| gross_profit_factor | 0.8692 |
| gross_win_rate | 0.4688 |
| sharpe_ratio | -4.5706 |
| sortino_ratio | -1.3177 |
| max_drawdown | 0.6050 |
| cagr | -0.4701 |
| net_avg_win | 49.7333 |
| net_avg_loss | -89.2024 |
| avg_hold_time_bars | 4.6786 |
| exposure | 0.0873 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
