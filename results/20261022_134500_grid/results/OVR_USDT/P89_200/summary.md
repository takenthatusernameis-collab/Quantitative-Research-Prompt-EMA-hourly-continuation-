# EMA Hourly Continuation — OVR/USDT P89_200

**Symbol:** OVR/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 145 |
| net_profit_factor | 0.4669 |
| net_win_rate | 0.4414 |
| gross_profit_factor | 0.8817 |
| gross_win_rate | 0.4759 |
| sharpe_ratio | -3.5002 |
| sortino_ratio | -0.8150 |
| max_drawdown | 0.4064 |
| cagr | -0.3154 |
| net_avg_win | 55.4146 |
| net_avg_loss | -93.7712 |
| avg_hold_time_bars | 15.6138 |
| exposure | 0.1887 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
