# EMA Hourly Continuation — SD/USDT P20_50

**Symbol:** SD/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 521 |
| net_profit_factor | 0.3546 |
| net_win_rate | 0.3685 |
| gross_profit_factor | 0.6424 |
| gross_win_rate | 0.3820 |
| sharpe_ratio | -9.8514 |
| sortino_ratio | -4.3010 |
| max_drawdown | 0.9500 |
| cagr | -0.8811 |
| net_avg_win | 27.1004 |
| net_avg_loss | -44.6040 |
| avg_hold_time_bars | 5.5355 |
| exposure | 0.2384 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
