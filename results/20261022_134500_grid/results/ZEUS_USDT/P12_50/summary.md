# EMA Hourly Continuation — ZEUS/USDT P12_50

**Symbol:** ZEUS/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 821 |
| net_profit_factor | 0.5511 |
| net_win_rate | 0.3691 |
| gross_profit_factor | 0.8122 |
| gross_win_rate | 0.3727 |
| sharpe_ratio | -11.0671 |
| sortino_ratio | -6.0234 |
| max_drawdown | 0.9824 |
| cagr | -0.9460 |
| net_avg_win | 39.7767 |
| net_avg_loss | -42.2178 |
| avg_hold_time_bars | 5.2960 |
| exposure | 0.3623 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
