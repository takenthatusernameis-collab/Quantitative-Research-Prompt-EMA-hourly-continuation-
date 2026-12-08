# EMA Hourly Continuation — PONKE/USDT P20_26

**Symbol:** PONKE/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 756 |
| net_profit_factor | 0.2870 |
| net_win_rate | 0.3029 |
| gross_profit_factor | 0.6737 |
| gross_win_rate | 0.3307 |
| sharpe_ratio | -16.5625 |
| sortino_ratio | -8.8711 |
| max_drawdown | 0.9983 |
| cagr | -0.9901 |
| net_avg_win | 17.5467 |
| net_avg_loss | -26.5677 |
| avg_hold_time_bars | 2.3810 |
| exposure | 0.1488 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
