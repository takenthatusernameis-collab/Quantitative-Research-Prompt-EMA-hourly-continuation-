# EMA Hourly Continuation — SPA/USDT P50_55

**Symbol:** SPA/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 450 |
| net_profit_factor | 0.1381 |
| net_win_rate | 0.2800 |
| gross_profit_factor | 0.5778 |
| gross_win_rate | 0.3644 |
| sharpe_ratio | -14.0034 |
| sortino_ratio | -5.9902 |
| max_drawdown | 0.9877 |
| cagr | -0.9597 |
| net_avg_win | 12.5609 |
| net_avg_loss | -35.3702 |
| avg_hold_time_bars | 3.2889 |
| exposure | 0.1233 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
