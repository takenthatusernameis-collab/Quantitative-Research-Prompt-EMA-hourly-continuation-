# EMA Hourly Continuation — VIRTUAL/USDT P20_89

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 386 |
| net_profit_factor | 0.7169 |
| net_win_rate | 0.5078 |
| gross_profit_factor | 1.0405 |
| gross_win_rate | 0.5104 |
| sharpe_ratio | -2.7241 |
| sortino_ratio | -1.0272 |
| max_drawdown | 0.5324 |
| cagr | -0.3820 |
| net_avg_win | 62.7488 |
| net_avg_loss | -90.2874 |
| avg_hold_time_bars | 11.1684 |
| exposure | 0.3563 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
