# EMA Hourly Continuation — SUPRA/USDT P21_89

**Symbol:** SUPRA/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 548 |
| net_profit_factor | 0.5687 |
| net_win_rate | 0.4288 |
| gross_profit_factor | 0.7706 |
| gross_win_rate | 0.4307 |
| sharpe_ratio | -5.9542 |
| sortino_ratio | -2.6612 |
| max_drawdown | 0.8289 |
| cagr | -0.7148 |
| net_avg_win | 46.0542 |
| net_avg_loss | -60.7956 |
| avg_hold_time_bars | 6.7901 |
| exposure | 0.3101 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
