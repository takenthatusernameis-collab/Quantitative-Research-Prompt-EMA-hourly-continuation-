# EMA Hourly Continuation — SUPRA/USDT P20_50

**Symbol:** SUPRA/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 690 |
| net_profit_factor | 0.5134 |
| net_win_rate | 0.4043 |
| gross_profit_factor | 0.8023 |
| gross_win_rate | 0.4058 |
| sharpe_ratio | -9.0869 |
| sortino_ratio | -4.5249 |
| max_drawdown | 0.9554 |
| cagr | -0.8911 |
| net_avg_win | 36.0084 |
| net_avg_loss | -47.6077 |
| avg_hold_time_bars | 3.4188 |
| exposure | 0.1966 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
