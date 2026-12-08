# EMA Hourly Continuation — DYM/USDT P144_200

**Symbol:** DYM/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 205 |
| net_profit_factor | 0.4888 |
| net_win_rate | 0.4439 |
| gross_profit_factor | 0.8187 |
| gross_win_rate | 0.4439 |
| sharpe_ratio | -4.3722 |
| sortino_ratio | -1.2133 |
| max_drawdown | 0.5553 |
| cagr | -0.4340 |
| net_avg_win | 56.8903 |
| net_avg_loss | -92.9033 |
| avg_hold_time_bars | 6.0146 |
| exposure | 0.1027 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
