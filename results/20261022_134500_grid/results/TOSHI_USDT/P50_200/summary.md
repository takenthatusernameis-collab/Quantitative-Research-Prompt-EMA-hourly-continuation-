# EMA Hourly Continuation — TOSHI/USDT P50_200

**Symbol:** TOSHI/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 257 |
| net_profit_factor | 0.5889 |
| net_win_rate | 0.4630 |
| gross_profit_factor | 0.9259 |
| gross_win_rate | 0.4786 |
| sharpe_ratio | -3.5818 |
| sortino_ratio | -1.0811 |
| max_drawdown | 0.5170 |
| cagr | -0.4041 |
| net_avg_win | 61.4898 |
| net_avg_loss | -90.0406 |
| avg_hold_time_bars | 15.7121 |
| exposure | 0.3337 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
