# EMA Hourly Continuation — QTUM/USDT P100_144

**Symbol:** QTUM/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 233 |
| net_profit_factor | 0.3654 |
| net_win_rate | 0.3948 |
| gross_profit_factor | 0.7555 |
| gross_win_rate | 0.4335 |
| sharpe_ratio | -6.1480 |
| sortino_ratio | -1.8188 |
| max_drawdown | 0.7062 |
| cagr | -0.5860 |
| net_avg_win | 43.8810 |
| net_avg_loss | -78.3609 |
| avg_hold_time_bars | 6.8670 |
| exposure | 0.1333 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
