# EMA Hourly Continuation — SD/USDT P12_55

**Symbol:** SD/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 562 |
| net_profit_factor | 0.4075 |
| net_win_rate | 0.3986 |
| gross_profit_factor | 0.6753 |
| gross_win_rate | 0.4093 |
| sharpe_ratio | -8.5467 |
| sortino_ratio | -3.8271 |
| max_drawdown | 0.9292 |
| cagr | -0.8494 |
| net_avg_win | 28.4496 |
| net_avg_loss | -46.2725 |
| avg_hold_time_bars | 7.5712 |
| exposure | 0.3517 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
