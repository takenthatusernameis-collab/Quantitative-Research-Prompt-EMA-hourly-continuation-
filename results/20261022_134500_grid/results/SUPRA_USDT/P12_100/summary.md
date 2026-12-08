# EMA Hourly Continuation — SUPRA/USDT P12_100

**Symbol:** SUPRA/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 579 |
| net_profit_factor | 0.6300 |
| net_win_rate | 0.4370 |
| gross_profit_factor | 0.8540 |
| gross_win_rate | 0.4404 |
| sharpe_ratio | -5.6314 |
| sortino_ratio | -2.5809 |
| max_drawdown | 0.8277 |
| cagr | -0.7052 |
| net_avg_win | 54.6812 |
| net_avg_loss | -67.3548 |
| avg_hold_time_bars | 9.2660 |
| exposure | 0.4471 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
