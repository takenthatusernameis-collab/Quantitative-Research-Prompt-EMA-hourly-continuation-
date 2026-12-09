# EMA Hourly Continuation — SPA/USDT P12_21

**Symbol:** SPA/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 597 |
| net_profit_factor | 0.2139 |
| net_win_rate | 0.3199 |
| gross_profit_factor | 0.6438 |
| gross_win_rate | 0.3534 |
| sharpe_ratio | -14.4833 |
| sortino_ratio | -6.9451 |
| max_drawdown | 0.9935 |
| cagr | -0.9741 |
| net_avg_win | 14.1503 |
| net_avg_loss | -31.1218 |
| avg_hold_time_bars | 4.4305 |
| exposure | 0.2204 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
