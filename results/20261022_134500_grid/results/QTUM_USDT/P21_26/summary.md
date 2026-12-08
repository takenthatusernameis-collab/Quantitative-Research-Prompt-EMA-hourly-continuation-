# EMA Hourly Continuation — QTUM/USDT P21_26

**Symbol:** QTUM/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 499 |
| net_profit_factor | 0.2720 |
| net_win_rate | 0.3467 |
| gross_profit_factor | 0.8512 |
| gross_win_rate | 0.4289 |
| sharpe_ratio | -12.5926 |
| sortino_ratio | -5.5746 |
| max_drawdown | 0.9816 |
| cagr | -0.9454 |
| net_avg_win | 21.1888 |
| net_avg_loss | -41.3472 |
| avg_hold_time_bars | 4.7515 |
| exposure | 0.1976 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
