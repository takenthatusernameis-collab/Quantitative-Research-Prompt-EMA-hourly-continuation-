# EMA Hourly Continuation — ORDER/USDT P8_100

**Symbol:** ORDER/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 359 |
| net_profit_factor | 0.5254 |
| net_win_rate | 0.4373 |
| gross_profit_factor | 0.7663 |
| gross_win_rate | 0.4429 |
| sharpe_ratio | -4.8066 |
| sortino_ratio | -1.7165 |
| max_drawdown | 0.6866 |
| cagr | -0.5677 |
| net_avg_win | 48.1530 |
| net_avg_loss | -71.2359 |
| avg_hold_time_bars | 22.1838 |
| exposure | 0.6637 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
