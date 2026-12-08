# EMA Hourly Continuation — GODS/USDT P89_200

**Symbol:** GODS/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 192 |
| net_profit_factor | 0.6113 |
| net_win_rate | 0.4792 |
| gross_profit_factor | 0.9666 |
| gross_win_rate | 0.4948 |
| sharpe_ratio | -2.7659 |
| sortino_ratio | -0.7385 |
| max_drawdown | 0.3899 |
| cagr | -0.2909 |
| net_avg_win | 64.1922 |
| net_avg_loss | -96.6143 |
| avg_hold_time_bars | 13.2812 |
| exposure | 0.2125 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
