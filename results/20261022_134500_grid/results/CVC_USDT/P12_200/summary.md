# EMA Hourly Continuation — CVC/USDT P12_200

**Symbol:** CVC/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 188 |
| net_profit_factor | 0.7431 |
| net_win_rate | 0.5053 |
| gross_profit_factor | 1.0046 |
| gross_win_rate | 0.5053 |
| sharpe_ratio | -1.5904 |
| sortino_ratio | -0.4159 |
| max_drawdown | 0.2991 |
| cagr | -0.1801 |
| net_avg_win | 72.5249 |
| net_avg_loss | -99.6941 |
| avg_hold_time_bars | 43.2926 |
| exposure | 0.6783 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
