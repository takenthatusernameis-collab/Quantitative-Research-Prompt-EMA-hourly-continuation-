# EMA Hourly Continuation — OVR/USDT P89_144

**Symbol:** OVR/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 177 |
| net_profit_factor | 0.2947 |
| net_win_rate | 0.3785 |
| gross_profit_factor | 0.6770 |
| gross_win_rate | 0.4124 |
| sharpe_ratio | -6.1870 |
| sortino_ratio | -1.5904 |
| max_drawdown | 0.6753 |
| cagr | -0.5601 |
| net_avg_win | 42.1142 |
| net_avg_loss | -87.0420 |
| avg_hold_time_bars | 7.3390 |
| exposure | 0.1082 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
