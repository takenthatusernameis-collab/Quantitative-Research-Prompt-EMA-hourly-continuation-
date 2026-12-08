# EMA Hourly Continuation — XAVA/USDT P12_50

**Symbol:** XAVA/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 468 |
| net_profit_factor | 0.2470 |
| net_win_rate | 0.3718 |
| gross_profit_factor | 0.6799 |
| gross_win_rate | 0.4145 |
| sharpe_ratio | -10.8836 |
| sortino_ratio | -4.5451 |
| max_drawdown | 0.9633 |
| cagr | -0.9100 |
| net_avg_win | 18.1527 |
| net_avg_loss | -43.5013 |
| avg_hold_time_bars | 10.0192 |
| exposure | 0.3907 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
