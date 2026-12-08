# EMA Hourly Continuation — CCD/USDT P26_34

**Symbol:** CCD/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 816 |
| net_profit_factor | 0.1012 |
| net_win_rate | 0.3064 |
| gross_profit_factor | 0.7914 |
| gross_win_rate | 0.3860 |
| sharpe_ratio | -13.2534 |
| sortino_ratio | -5.5679 |
| max_drawdown | 0.9997 |
| cagr | -0.9580 |
| net_avg_win | 4.5029 |
| net_avg_loss | -19.6508 |
| avg_hold_time_bars | 3.0931 |
| exposure | 0.1142 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
