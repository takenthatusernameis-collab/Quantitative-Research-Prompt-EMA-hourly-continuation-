# EMA Hourly Continuation — ORDER/USDT P8_89

**Symbol:** ORDER/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 392 |
| net_profit_factor | 0.5840 |
| net_win_rate | 0.4617 |
| gross_profit_factor | 0.8635 |
| gross_win_rate | 0.4668 |
| sharpe_ratio | -4.2920 |
| sortino_ratio | -1.6199 |
| max_drawdown | 0.6591 |
| cagr | -0.5373 |
| net_avg_win | 50.5629 |
| net_avg_loss | -74.2752 |
| avg_hold_time_bars | 19.2143 |
| exposure | 0.6277 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
