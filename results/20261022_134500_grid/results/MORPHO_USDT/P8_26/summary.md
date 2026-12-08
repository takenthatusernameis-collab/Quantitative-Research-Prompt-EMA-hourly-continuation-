# EMA Hourly Continuation — MORPHO/USDT P8_26

**Symbol:** MORPHO/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 834 |
| net_profit_factor | 0.4139 |
| net_win_rate | 0.4245 |
| gross_profit_factor | 0.8537 |
| gross_win_rate | 0.4592 |
| sharpe_ratio | -10.6885 |
| sortino_ratio | -5.9020 |
| max_drawdown | 0.9825 |
| cagr | -0.9468 |
| net_avg_win | 19.5917 |
| net_avg_loss | -34.9081 |
| avg_hold_time_bars | 3.7266 |
| exposure | 0.2590 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
