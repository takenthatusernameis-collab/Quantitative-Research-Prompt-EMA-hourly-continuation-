# EMA Hourly Continuation — LRC/USDT P8_55

**Symbol:** LRC/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 728 |
| net_profit_factor | 0.4167 |
| net_win_rate | 0.3764 |
| gross_profit_factor | 0.6961 |
| gross_win_rate | 0.3887 |
| sharpe_ratio | -10.9058 |
| sortino_ratio | -5.6087 |
| max_drawdown | 0.9768 |
| cagr | -0.9356 |
| net_avg_win | 25.4591 |
| net_avg_loss | -36.8766 |
| avg_hold_time_bars | 7.7679 |
| exposure | 0.4713 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
