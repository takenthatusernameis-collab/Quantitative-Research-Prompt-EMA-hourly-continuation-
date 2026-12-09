# EMA Hourly Continuation — DAO/USDT P8_144

**Symbol:** DAO/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 513 |
| net_profit_factor | 0.3028 |
| net_win_rate | 0.3470 |
| gross_profit_factor | 0.5051 |
| gross_win_rate | 0.3509 |
| sharpe_ratio | -9.7976 |
| sortino_ratio | -4.2471 |
| max_drawdown | 0.9410 |
| cagr | -0.8715 |
| net_avg_win | 22.9364 |
| net_avg_loss | -40.2420 |
| avg_hold_time_bars | 15.5419 |
| exposure | 0.6644 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
