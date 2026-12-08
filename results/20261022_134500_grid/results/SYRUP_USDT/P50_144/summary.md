# EMA Hourly Continuation — SYRUP/USDT P50_144

**Symbol:** SYRUP/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 233 |
| net_profit_factor | 0.8987 |
| net_win_rate | 0.5494 |
| gross_profit_factor | 1.2278 |
| gross_win_rate | 0.5536 |
| sharpe_ratio | -0.6219 |
| sortino_ratio | -0.1850 |
| max_drawdown | 0.2911 |
| cagr | -0.0861 |
| net_avg_win | 80.9729 |
| net_avg_loss | -109.8420 |
| avg_hold_time_bars | 14.5494 |
| exposure | 0.2802 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
