# EMA Hourly Continuation — ORAI/USDT P8_50

**Symbol:** ORAI/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 669 |
| net_profit_factor | 0.6228 |
| net_win_rate | 0.4514 |
| gross_profit_factor | 0.8896 |
| gross_win_rate | 0.4559 |
| sharpe_ratio | -5.9239 |
| sortino_ratio | -2.9015 |
| max_drawdown | 0.8588 |
| cagr | -0.7544 |
| net_avg_win | 46.6924 |
| net_avg_loss | -61.6890 |
| avg_hold_time_bars | 7.5172 |
| exposure | 0.4191 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
