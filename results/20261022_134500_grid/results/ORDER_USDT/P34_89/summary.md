# EMA Hourly Continuation — ORDER/USDT P34_89

**Symbol:** ORDER/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 342 |
| net_profit_factor | 0.6109 |
| net_win_rate | 0.4912 |
| gross_profit_factor | 0.9786 |
| gross_win_rate | 0.4971 |
| sharpe_ratio | -3.8379 |
| sortino_ratio | -1.3476 |
| max_drawdown | 0.5940 |
| cagr | -0.4780 |
| net_avg_win | 55.0846 |
| net_avg_loss | -87.0632 |
| avg_hold_time_bars | 9.1287 |
| exposure | 0.2602 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
