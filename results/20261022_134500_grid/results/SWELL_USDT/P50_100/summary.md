# EMA Hourly Continuation — SWELL/USDT P50_100

**Symbol:** SWELL/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 405 |
| net_profit_factor | 0.4941 |
| net_win_rate | 0.4173 |
| gross_profit_factor | 0.7705 |
| gross_win_rate | 0.4247 |
| sharpe_ratio | -6.4525 |
| sortino_ratio | -2.4765 |
| max_drawdown | 0.8153 |
| cagr | -0.6968 |
| net_avg_win | 46.5214 |
| net_avg_loss | -67.4240 |
| avg_hold_time_bars | 5.6247 |
| exposure | 0.1898 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
