# EMA Hourly Continuation — MORPHO/USDT P8_21

**Symbol:** MORPHO/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 902 |
| net_profit_factor | 0.3462 |
| net_win_rate | 0.4113 |
| gross_profit_factor | 0.7846 |
| gross_win_rate | 0.4457 |
| sharpe_ratio | -12.6042 |
| sortino_ratio | -7.2249 |
| max_drawdown | 0.9937 |
| cagr | -0.9747 |
| net_avg_win | 14.1812 |
| net_avg_loss | -28.6180 |
| avg_hold_time_bars | 2.9191 |
| exposure | 0.2194 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
