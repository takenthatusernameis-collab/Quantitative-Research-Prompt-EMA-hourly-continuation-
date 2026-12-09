# EMA Hourly Continuation — GHX/USDT P100_200

**Symbol:** GHX/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 263 |
| net_profit_factor | 0.2610 |
| net_win_rate | 0.3536 |
| gross_profit_factor | 0.4977 |
| gross_win_rate | 0.3688 |
| sharpe_ratio | -7.4078 |
| sortino_ratio | -2.2981 |
| max_drawdown | 0.7926 |
| cagr | -0.6797 |
| net_avg_win | 29.9881 |
| net_avg_loss | -62.8589 |
| avg_hold_time_bars | 9.5133 |
| exposure | 0.2085 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
