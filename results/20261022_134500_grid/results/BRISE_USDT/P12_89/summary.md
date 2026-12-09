# EMA Hourly Continuation — BRISE/USDT P12_89

**Symbol:** BRISE/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 574 |
| net_profit_factor | 0.4505 |
| net_win_rate | 0.3659 |
| gross_profit_factor | 0.6640 |
| gross_win_rate | 0.3659 |
| sharpe_ratio | -9.1358 |
| sortino_ratio | -4.2104 |
| max_drawdown | 0.9357 |
| cagr | -0.8620 |
| net_avg_win | 36.4510 |
| net_avg_loss | -46.6799 |
| avg_hold_time_bars | 10.8502 |
| exposure | 0.5190 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
