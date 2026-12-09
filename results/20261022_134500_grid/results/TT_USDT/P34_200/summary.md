# EMA Hourly Continuation — TT/USDT P34_200

**Symbol:** TT/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 576 |
| net_profit_factor | 0.3904 |
| net_win_rate | 0.3299 |
| gross_profit_factor | 0.5735 |
| gross_win_rate | 0.3299 |
| sharpe_ratio | -7.6553 |
| sortino_ratio | -2.5775 |
| max_drawdown | 0.9575 |
| cagr | -0.7093 |
| net_avg_win | 32.2141 |
| net_avg_loss | -40.6157 |
| avg_hold_time_bars | 20.4097 |
| exposure | 0.5320 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
