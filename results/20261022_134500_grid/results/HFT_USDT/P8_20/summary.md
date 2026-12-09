# EMA Hourly Continuation — HFT/USDT P8_20

**Symbol:** HFT/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 740 |
| net_profit_factor | 0.3321 |
| net_win_rate | 0.3865 |
| gross_profit_factor | 0.6325 |
| gross_win_rate | 0.4027 |
| sharpe_ratio | -11.6379 |
| sortino_ratio | -6.0353 |
| max_drawdown | 0.9849 |
| cagr | -0.9509 |
| net_avg_win | 17.1180 |
| net_avg_loss | -32.4669 |
| avg_hold_time_bars | 5.8122 |
| exposure | 0.3555 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
