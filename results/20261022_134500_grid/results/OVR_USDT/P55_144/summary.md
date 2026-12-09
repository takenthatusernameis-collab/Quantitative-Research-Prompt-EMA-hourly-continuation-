# EMA Hourly Continuation — OVR/USDT P55_144

**Symbol:** OVR/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 179 |
| net_profit_factor | 0.4306 |
| net_win_rate | 0.4190 |
| gross_profit_factor | 0.7636 |
| gross_win_rate | 0.4358 |
| sharpe_ratio | -4.6654 |
| sortino_ratio | -1.1970 |
| max_drawdown | 0.5519 |
| cagr | -0.4435 |
| net_avg_win | 55.6517 |
| net_avg_loss | -93.2028 |
| avg_hold_time_bars | 13.0503 |
| exposure | 0.1947 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
