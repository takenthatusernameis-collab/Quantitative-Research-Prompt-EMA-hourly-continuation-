# EMA Hourly Continuation — OVR/USDT P50_144

**Symbol:** OVR/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 185 |
| net_profit_factor | 0.4682 |
| net_win_rate | 0.4378 |
| gross_profit_factor | 0.8266 |
| gross_win_rate | 0.4541 |
| sharpe_ratio | -4.2220 |
| sortino_ratio | -1.1002 |
| max_drawdown | 0.5192 |
| cagr | -0.4141 |
| net_avg_win | 56.4370 |
| net_avg_loss | -93.8771 |
| avg_hold_time_bars | 14.4270 |
| exposure | 0.2224 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
