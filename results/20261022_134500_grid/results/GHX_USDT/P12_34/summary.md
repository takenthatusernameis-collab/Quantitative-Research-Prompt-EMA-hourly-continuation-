# EMA Hourly Continuation — GHX/USDT P12_34

**Symbol:** GHX/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 652 |
| net_profit_factor | 0.2765 |
| net_win_rate | 0.3620 |
| gross_profit_factor | 0.6082 |
| gross_win_rate | 0.3880 |
| sharpe_ratio | -12.7235 |
| sortino_ratio | -6.2046 |
| max_drawdown | 0.9885 |
| cagr | -0.9613 |
| net_avg_win | 16.0082 |
| net_avg_loss | -32.8406 |
| avg_hold_time_bars | 4.7178 |
| exposure | 0.2563 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
