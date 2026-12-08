# EMA Hourly Continuation — ACT/USDT P89_200

**Symbol:** ACT/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 184 |
| net_profit_factor | 0.5720 |
| net_win_rate | 0.4511 |
| gross_profit_factor | 0.7992 |
| gross_win_rate | 0.4511 |
| sharpe_ratio | -3.0709 |
| sortino_ratio | -0.7950 |
| max_drawdown | 0.4129 |
| cagr | -0.3131 |
| net_avg_win | 64.7464 |
| net_avg_loss | -93.0263 |
| avg_hold_time_bars | 17.3424 |
| exposure | 0.2659 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
