# EMA Hourly Continuation — XRD/USDT P21_144

**Symbol:** XRD/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 228 |
| net_profit_factor | 0.6119 |
| net_win_rate | 0.4298 |
| gross_profit_factor | 0.7932 |
| gross_win_rate | 0.4386 |
| sharpe_ratio | -3.1995 |
| sortino_ratio | -0.9213 |
| max_drawdown | 0.4613 |
| cagr | -0.3511 |
| net_avg_win | 71.9204 |
| net_avg_loss | -88.6028 |
| avg_hold_time_bars | 32.6360 |
| exposure | 0.6201 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
