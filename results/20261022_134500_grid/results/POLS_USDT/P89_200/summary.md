# EMA Hourly Continuation — POLS/USDT P89_200

**Symbol:** POLS/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 353 |
| net_profit_factor | 0.3098 |
| net_win_rate | 0.3059 |
| gross_profit_factor | 0.4923 |
| gross_win_rate | 0.3144 |
| sharpe_ratio | -9.2072 |
| sortino_ratio | -3.3102 |
| max_drawdown | 0.8986 |
| cagr | -0.8037 |
| net_avg_win | 37.0898 |
| net_avg_loss | -52.7786 |
| avg_hold_time_bars | 9.5921 |
| exposure | 0.2822 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
