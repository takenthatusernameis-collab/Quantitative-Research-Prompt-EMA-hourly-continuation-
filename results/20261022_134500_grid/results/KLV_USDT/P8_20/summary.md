# EMA Hourly Continuation — KLV/USDT P8_20

**Symbol:** KLV/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 779 |
| net_profit_factor | 0.2212 |
| net_win_rate | 0.3286 |
| gross_profit_factor | 0.5477 |
| gross_win_rate | 0.3569 |
| sharpe_ratio | -16.7540 |
| sortino_ratio | -9.1950 |
| max_drawdown | 0.9989 |
| cagr | -0.9931 |
| net_avg_win | 11.0811 |
| net_avg_loss | -24.5234 |
| avg_hold_time_bars | 4.8845 |
| exposure | 0.3171 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
