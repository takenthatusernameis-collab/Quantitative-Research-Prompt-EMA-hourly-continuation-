# EMA Hourly Continuation — C98/USDT P55_89

**Symbol:** C98/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 379 |
| net_profit_factor | 0.4524 |
| net_win_rate | 0.4406 |
| gross_profit_factor | 0.8577 |
| gross_win_rate | 0.4723 |
| sharpe_ratio | -6.0302 |
| sortino_ratio | -2.2610 |
| max_drawdown | 0.7724 |
| cagr | -0.6567 |
| net_avg_win | 38.0236 |
| net_avg_loss | -66.2149 |
| avg_hold_time_bars | 5.2586 |
| exposure | 0.1661 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
