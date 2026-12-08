# EMA Hourly Continuation — ELA/USDT P20_144

**Symbol:** ELA/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 364 |
| net_profit_factor | 0.4392 |
| net_win_rate | 0.3956 |
| gross_profit_factor | 0.6284 |
| gross_win_rate | 0.3956 |
| sharpe_ratio | -5.9442 |
| sortino_ratio | -2.1523 |
| max_drawdown | 0.7595 |
| cagr | -0.6446 |
| net_avg_win | 41.1944 |
| net_avg_loss | -61.3970 |
| avg_hold_time_bars | 16.8929 |
| exposure | 0.5124 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
