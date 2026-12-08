# EMA Hourly Continuation — SUKU/USDT P50_55

**Symbol:** SUKU/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 706 |
| net_profit_factor | 0.1893 |
| net_win_rate | 0.3059 |
| gross_profit_factor | 0.6591 |
| gross_win_rate | 0.3754 |
| sharpe_ratio | -12.2451 |
| sortino_ratio | -4.7811 |
| max_drawdown | 0.9985 |
| cagr | -0.9254 |
| net_avg_win | 10.7928 |
| net_avg_loss | -25.1357 |
| avg_hold_time_bars | 3.7805 |
| exposure | 0.1213 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
