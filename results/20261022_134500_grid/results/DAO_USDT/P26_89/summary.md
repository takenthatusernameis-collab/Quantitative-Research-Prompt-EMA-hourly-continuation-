# EMA Hourly Continuation — DAO/USDT P26_89

**Symbol:** DAO/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 580 |
| net_profit_factor | 0.2035 |
| net_win_rate | 0.2810 |
| gross_profit_factor | 0.3745 |
| gross_win_rate | 0.2914 |
| sharpe_ratio | -13.7721 |
| sortino_ratio | -6.4306 |
| max_drawdown | 0.9883 |
| cagr | -0.9600 |
| net_avg_win | 15.4852 |
| net_avg_loss | -29.7418 |
| avg_hold_time_bars | 6.8793 |
| exposure | 0.3325 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
