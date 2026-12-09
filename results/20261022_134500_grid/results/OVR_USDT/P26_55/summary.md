# EMA Hourly Continuation — OVR/USDT P26_55

**Symbol:** OVR/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 315 |
| net_profit_factor | 0.3791 |
| net_win_rate | 0.4476 |
| gross_profit_factor | 0.8344 |
| gross_win_rate | 0.4825 |
| sharpe_ratio | -6.3190 |
| sortino_ratio | -2.1692 |
| max_drawdown | 0.7678 |
| cagr | -0.6538 |
| net_avg_win | 33.1680 |
| net_avg_loss | -70.9066 |
| avg_hold_time_bars | 6.2952 |
| exposure | 0.1653 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
