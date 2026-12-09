# EMA Hourly Continuation — OVR/USDT P12_21

**Symbol:** OVR/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 586 |
| net_profit_factor | 0.1451 |
| net_win_rate | 0.3106 |
| gross_profit_factor | 0.4514 |
| gross_win_rate | 0.3584 |
| sharpe_ratio | -15.6870 |
| sortino_ratio | -7.6467 |
| max_drawdown | 0.9968 |
| cagr | -0.9849 |
| net_avg_win | 9.2943 |
| net_avg_loss | -28.8600 |
| avg_hold_time_bars | 3.9795 |
| exposure | 0.1943 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
