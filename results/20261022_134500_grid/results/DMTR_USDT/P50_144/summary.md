# EMA Hourly Continuation — DMTR/USDT P50_144

**Symbol:** DMTR/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 233 |
| net_profit_factor | 0.5582 |
| net_win_rate | 0.4721 |
| gross_profit_factor | 0.8450 |
| gross_win_rate | 0.4721 |
| sharpe_ratio | -3.3463 |
| sortino_ratio | -0.9791 |
| max_drawdown | 0.5074 |
| cagr | -0.3685 |
| net_avg_win | 53.6548 |
| net_avg_loss | -85.9690 |
| avg_hold_time_bars | 10.9227 |
| exposure | 0.2121 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
