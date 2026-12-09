# EMA Hourly Continuation — KRL/USDT P21_55

**Symbol:** KRL/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 263 |
| net_profit_factor | 0.1826 |
| net_win_rate | 0.3194 |
| gross_profit_factor | 0.7251 |
| gross_win_rate | 0.4106 |
| sharpe_ratio | -10.6178 |
| sortino_ratio | -3.5180 |
| max_drawdown | 0.9336 |
| cagr | -0.8620 |
| net_avg_win | 24.8372 |
| net_avg_loss | -63.8134 |
| avg_hold_time_bars | 12.6046 |
| exposure | 0.2762 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
