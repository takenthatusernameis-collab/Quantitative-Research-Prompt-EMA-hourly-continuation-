# EMA Hourly Continuation — BAN/USDT P8_20

**Symbol:** BAN/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 890 |
| net_profit_factor | 0.4181 |
| net_win_rate | 0.4067 |
| gross_profit_factor | 0.8720 |
| gross_win_rate | 0.4517 |
| sharpe_ratio | -12.6735 |
| sortino_ratio | -7.2339 |
| max_drawdown | 0.9935 |
| cagr | -0.9738 |
| net_avg_win | 19.7166 |
| net_avg_loss | -32.3281 |
| avg_hold_time_bars | 3.2955 |
| exposure | 0.2444 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
