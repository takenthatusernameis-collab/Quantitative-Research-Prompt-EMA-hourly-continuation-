# EMA Hourly Continuation — BRISE/USDT P12_26

**Symbol:** BRISE/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 843 |
| net_profit_factor | 0.2400 |
| net_win_rate | 0.2716 |
| gross_profit_factor | 0.4624 |
| gross_win_rate | 0.2728 |
| sharpe_ratio | -17.1889 |
| sortino_ratio | -9.7812 |
| max_drawdown | 0.9983 |
| cagr | -0.9903 |
| net_avg_win | 13.7631 |
| net_avg_loss | -21.3914 |
| avg_hold_time_bars | 2.3950 |
| exposure | 0.1683 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
