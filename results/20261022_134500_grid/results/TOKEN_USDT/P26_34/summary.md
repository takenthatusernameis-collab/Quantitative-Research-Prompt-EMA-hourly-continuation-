# EMA Hourly Continuation — TOKEN/USDT P26_34

**Symbol:** TOKEN/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 560 |
| net_profit_factor | 0.2612 |
| net_win_rate | 0.3964 |
| gross_profit_factor | 0.7477 |
| gross_win_rate | 0.4500 |
| sharpe_ratio | -11.8769 |
| sortino_ratio | -5.4996 |
| max_drawdown | 0.9795 |
| cagr | -0.9414 |
| net_avg_win | 15.5973 |
| net_avg_loss | -39.2230 |
| avg_hold_time_bars | 2.4696 |
| exposure | 0.1153 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
