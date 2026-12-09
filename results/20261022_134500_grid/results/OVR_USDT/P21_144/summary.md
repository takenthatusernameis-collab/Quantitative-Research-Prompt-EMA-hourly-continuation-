# EMA Hourly Continuation — OVR/USDT P21_144

**Symbol:** OVR/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 198 |
| net_profit_factor | 0.4834 |
| net_win_rate | 0.4394 |
| gross_profit_factor | 0.7814 |
| gross_win_rate | 0.4444 |
| sharpe_ratio | -4.1642 |
| sortino_ratio | -1.1048 |
| max_drawdown | 0.5574 |
| cagr | -0.4280 |
| net_avg_win | 57.5107 |
| net_avg_loss | -93.2518 |
| avg_hold_time_bars | 28.7828 |
| exposure | 0.4749 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
