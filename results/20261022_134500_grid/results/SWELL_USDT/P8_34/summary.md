# EMA Hourly Continuation — SWELL/USDT P8_34

**Symbol:** SWELL/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 733 |
| net_profit_factor | 0.4200 |
| net_win_rate | 0.3793 |
| gross_profit_factor | 0.7045 |
| gross_win_rate | 0.3888 |
| sharpe_ratio | -10.8087 |
| sortino_ratio | -5.5580 |
| max_drawdown | 0.9771 |
| cagr | -0.9352 |
| net_avg_win | 25.4380 |
| net_avg_loss | -37.0024 |
| avg_hold_time_bars | 5.6439 |
| exposure | 0.3448 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
