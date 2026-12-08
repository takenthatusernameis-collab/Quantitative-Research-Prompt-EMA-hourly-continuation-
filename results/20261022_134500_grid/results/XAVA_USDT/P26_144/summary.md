# EMA Hourly Continuation — XAVA/USDT P26_144

**Symbol:** XAVA/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 223 |
| net_profit_factor | 0.4728 |
| net_win_rate | 0.4574 |
| gross_profit_factor | 0.8487 |
| gross_win_rate | 0.4709 |
| sharpe_ratio | -4.1871 |
| sortino_ratio | -1.1971 |
| max_drawdown | 0.6035 |
| cagr | -0.4403 |
| net_avg_win | 48.2138 |
| net_avg_loss | -85.9602 |
| avg_hold_time_bars | 24.8700 |
| exposure | 0.4622 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
