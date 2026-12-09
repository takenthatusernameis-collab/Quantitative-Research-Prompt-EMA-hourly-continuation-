# EMA Hourly Continuation — OVR/USDT P12_55

**Symbol:** OVR/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 376 |
| net_profit_factor | 0.4184 |
| net_win_rate | 0.4229 |
| gross_profit_factor | 0.7559 |
| gross_win_rate | 0.4335 |
| sharpe_ratio | -6.8805 |
| sortino_ratio | -2.5450 |
| max_drawdown | 0.8265 |
| cagr | -0.7197 |
| net_avg_win | 37.3175 |
| net_avg_loss | -65.3547 |
| avg_hold_time_bars | 12.3165 |
| exposure | 0.3859 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
