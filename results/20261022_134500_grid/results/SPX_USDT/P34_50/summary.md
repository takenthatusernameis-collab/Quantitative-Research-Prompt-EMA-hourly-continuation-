# EMA Hourly Continuation — SPX/USDT P34_50

**Symbol:** SPX/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 532 |
| net_profit_factor | 0.4378 |
| net_win_rate | 0.4117 |
| gross_profit_factor | 0.8029 |
| gross_win_rate | 0.4267 |
| sharpe_ratio | -9.1776 |
| sortino_ratio | -4.0008 |
| max_drawdown | 0.9422 |
| cagr | -0.8718 |
| net_avg_win | 33.4731 |
| net_avg_loss | -53.4970 |
| avg_hold_time_bars | 2.5132 |
| exposure | 0.1105 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
