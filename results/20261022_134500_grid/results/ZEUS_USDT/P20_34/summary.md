# EMA Hourly Continuation — ZEUS/USDT P20_34

**Symbol:** ZEUS/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 820 |
| net_profit_factor | 0.4258 |
| net_win_rate | 0.3451 |
| gross_profit_factor | 0.7820 |
| gross_win_rate | 0.3585 |
| sharpe_ratio | -13.9287 |
| sortino_ratio | -7.6889 |
| max_drawdown | 0.9946 |
| cagr | -0.9779 |
| net_avg_win | 26.0662 |
| net_avg_loss | -32.2583 |
| avg_hold_time_bars | 2.5366 |
| exposure | 0.1733 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
