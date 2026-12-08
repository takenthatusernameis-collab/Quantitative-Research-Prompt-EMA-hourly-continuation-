# EMA Hourly Continuation — XRD/USDT P20_50

**Symbol:** XRD/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 506 |
| net_profit_factor | 0.3865 |
| net_win_rate | 0.3893 |
| gross_profit_factor | 0.6683 |
| gross_win_rate | 0.3933 |
| sharpe_ratio | -8.8342 |
| sortino_ratio | -3.7938 |
| max_drawdown | 0.9295 |
| cagr | -0.8455 |
| net_avg_win | 29.5038 |
| net_avg_loss | -48.6664 |
| avg_hold_time_bars | 7.0534 |
| exposure | 0.2974 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
