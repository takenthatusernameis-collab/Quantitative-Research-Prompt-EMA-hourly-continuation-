# EMA Hourly Continuation — SUPRA/USDT P8_26

**Symbol:** SUPRA/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1004 |
| net_profit_factor | 0.5295 |
| net_win_rate | 0.3685 |
| gross_profit_factor | 0.8782 |
| gross_win_rate | 0.3735 |
| sharpe_ratio | -13.4547 |
| sortino_ratio | -8.1060 |
| max_drawdown | 0.9963 |
| cagr | -0.9821 |
| net_avg_win | 30.2994 |
| net_avg_loss | -33.3919 |
| avg_hold_time_bars | 3.0946 |
| exposure | 0.2589 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
