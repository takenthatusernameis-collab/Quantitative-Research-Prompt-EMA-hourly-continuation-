# EMA Hourly Continuation — STORJ/USDT P20_89

**Symbol:** STORJ/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 402 |
| net_profit_factor | 0.4618 |
| net_win_rate | 0.4403 |
| gross_profit_factor | 0.7828 |
| gross_win_rate | 0.4453 |
| sharpe_ratio | -5.7729 |
| sortino_ratio | -2.2101 |
| max_drawdown | 0.7808 |
| cagr | -0.6516 |
| net_avg_win | 37.0336 |
| net_avg_loss | -63.0918 |
| avg_hold_time_bars | 12.9851 |
| exposure | 0.4350 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
