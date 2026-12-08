# EMA Hourly Continuation — MORPHO/USDT P20_55

**Symbol:** MORPHO/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 502 |
| net_profit_factor | 0.4337 |
| net_win_rate | 0.4303 |
| gross_profit_factor | 0.8174 |
| gross_win_rate | 0.4502 |
| sharpe_ratio | -7.8076 |
| sortino_ratio | -3.3266 |
| max_drawdown | 0.9014 |
| cagr | -0.8094 |
| net_avg_win | 31.8007 |
| net_avg_loss | -55.3716 |
| avg_hold_time_bars | 5.5060 |
| exposure | 0.2303 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
