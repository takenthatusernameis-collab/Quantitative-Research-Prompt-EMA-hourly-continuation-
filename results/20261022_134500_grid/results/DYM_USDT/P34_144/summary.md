# EMA Hourly Continuation — DYM/USDT P34_144

**Symbol:** DYM/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 267 |
| net_profit_factor | 0.7632 |
| net_win_rate | 0.4981 |
| gross_profit_factor | 1.0467 |
| gross_win_rate | 0.5094 |
| sharpe_ratio | -1.9984 |
| sortino_ratio | -0.6298 |
| max_drawdown | 0.4031 |
| cagr | -0.2569 |
| net_avg_win | 80.9810 |
| net_avg_loss | -105.3158 |
| avg_hold_time_bars | 17.8090 |
| exposure | 0.3962 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
