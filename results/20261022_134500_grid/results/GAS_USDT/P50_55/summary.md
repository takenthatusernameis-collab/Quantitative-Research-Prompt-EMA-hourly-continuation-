# EMA Hourly Continuation — GAS/USDT P50_55

**Symbol:** GAS/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 473 |
| net_profit_factor | 0.1538 |
| net_win_rate | 0.2812 |
| gross_profit_factor | 0.7198 |
| gross_win_rate | 0.4059 |
| sharpe_ratio | -14.7381 |
| sortino_ratio | -6.5983 |
| max_drawdown | 0.9930 |
| cagr | -0.9733 |
| net_avg_win | 13.5744 |
| net_avg_loss | -34.5157 |
| avg_hold_time_bars | 2.9873 |
| exposure | 0.1177 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
