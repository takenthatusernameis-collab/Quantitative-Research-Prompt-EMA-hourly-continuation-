# EMA Hourly Continuation — ALEPH/USDT P21_100

**Symbol:** ALEPH/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 337 |
| net_profit_factor | 0.4763 |
| net_win_rate | 0.4510 |
| gross_profit_factor | 0.7864 |
| gross_win_rate | 0.4570 |
| sharpe_ratio | -5.0901 |
| sortino_ratio | -1.7533 |
| max_drawdown | 0.7081 |
| cagr | -0.5806 |
| net_avg_win | 41.6393 |
| net_avg_loss | -71.8250 |
| avg_hold_time_bars | 11.5193 |
| exposure | 0.3235 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
