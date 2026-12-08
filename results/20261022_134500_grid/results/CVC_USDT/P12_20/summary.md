# EMA Hourly Continuation — CVC/USDT P12_20

**Symbol:** CVC/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 531 |
| net_profit_factor | 0.3410 |
| net_win_rate | 0.4218 |
| gross_profit_factor | 0.9120 |
| gross_win_rate | 0.4595 |
| sharpe_ratio | -10.0075 |
| sortino_ratio | -4.4595 |
| max_drawdown | 0.9576 |
| cagr | -0.8969 |
| net_avg_win | 22.0682 |
| net_avg_loss | -47.2251 |
| avg_hold_time_bars | 4.6855 |
| exposure | 0.2073 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
