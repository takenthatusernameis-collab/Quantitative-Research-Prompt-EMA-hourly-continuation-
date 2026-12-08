# EMA Hourly Continuation — ELA/USDT P12_26

**Symbol:** ELA/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 808 |
| net_profit_factor | 0.3123 |
| net_win_rate | 0.3478 |
| gross_profit_factor | 0.6356 |
| gross_win_rate | 0.3787 |
| sharpe_ratio | -14.3359 |
| sortino_ratio | -7.8530 |
| max_drawdown | 0.9961 |
| cagr | -0.9817 |
| net_avg_win | 16.0969 |
| net_avg_loss | -27.4794 |
| avg_hold_time_bars | 3.6844 |
| exposure | 0.2481 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
