# EMA Hourly Continuation — SYRUP/USDT P26_89

**Symbol:** SYRUP/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 326 |
| net_profit_factor | 0.6837 |
| net_win_rate | 0.4969 |
| gross_profit_factor | 1.0191 |
| gross_win_rate | 0.5031 |
| sharpe_ratio | -2.9333 |
| sortino_ratio | -1.0051 |
| max_drawdown | 0.5106 |
| cagr | -0.3815 |
| net_avg_win | 64.7067 |
| net_avg_loss | -93.4882 |
| avg_hold_time_bars | 14.2577 |
| exposure | 0.3842 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
