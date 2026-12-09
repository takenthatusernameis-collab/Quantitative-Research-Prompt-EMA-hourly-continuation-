# EMA Hourly Continuation — OVR/USDT P20_26

**Symbol:** OVR/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 442 |
| net_profit_factor | 0.1266 |
| net_win_rate | 0.2896 |
| gross_profit_factor | 0.4993 |
| gross_win_rate | 0.3778 |
| sharpe_ratio | -14.3346 |
| sortino_ratio | -6.1890 |
| max_drawdown | 0.9915 |
| cagr | -0.9690 |
| net_avg_win | 11.2285 |
| net_avg_loss | -36.1512 |
| avg_hold_time_bars | 3.2692 |
| exposure | 0.1204 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
