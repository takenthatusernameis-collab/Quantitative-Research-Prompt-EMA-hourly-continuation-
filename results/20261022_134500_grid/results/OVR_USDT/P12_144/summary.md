# EMA Hourly Continuation — OVR/USDT P12_144

**Symbol:** OVR/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 210 |
| net_profit_factor | 0.4060 |
| net_win_rate | 0.3952 |
| gross_profit_factor | 0.6544 |
| gross_win_rate | 0.4048 |
| sharpe_ratio | -5.2751 |
| sortino_ratio | -1.4311 |
| max_drawdown | 0.6388 |
| cagr | -0.5245 |
| net_avg_win | 52.5993 |
| net_avg_loss | -84.6756 |
| avg_hold_time_bars | 34.9190 |
| exposure | 0.6111 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
