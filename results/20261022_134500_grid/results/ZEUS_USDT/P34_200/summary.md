# EMA Hourly Continuation — ZEUS/USDT P34_200

**Symbol:** ZEUS/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 333 |
| net_profit_factor | 0.4867 |
| net_win_rate | 0.3634 |
| gross_profit_factor | 0.6513 |
| gross_win_rate | 0.3664 |
| sharpe_ratio | -6.5500 |
| sortino_ratio | -2.2604 |
| max_drawdown | 0.7831 |
| cagr | -0.6624 |
| net_avg_win | 60.6581 |
| net_avg_loss | -71.1313 |
| avg_hold_time_bars | 18.4204 |
| exposure | 0.5112 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
