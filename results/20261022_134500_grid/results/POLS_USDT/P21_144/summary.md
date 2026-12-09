# EMA Hourly Continuation — POLS/USDT P21_144

**Symbol:** POLS/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 419 |
| net_profit_factor | 0.3608 |
| net_win_rate | 0.3484 |
| gross_profit_factor | 0.5892 |
| gross_win_rate | 0.3628 |
| sharpe_ratio | -8.5912 |
| sortino_ratio | -3.3423 |
| max_drawdown | 0.9008 |
| cagr | -0.8061 |
| net_avg_win | 34.5673 |
| net_avg_loss | -51.2441 |
| avg_hold_time_bars | 15.3842 |
| exposure | 0.5372 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
