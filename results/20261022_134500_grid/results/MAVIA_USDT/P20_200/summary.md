# EMA Hourly Continuation — MAVIA/USDT P20_200

**Symbol:** MAVIA/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 255 |
| net_profit_factor | 0.7143 |
| net_win_rate | 0.4863 |
| gross_profit_factor | 0.9717 |
| gross_win_rate | 0.4941 |
| sharpe_ratio | -2.2641 |
| sortino_ratio | -0.6952 |
| max_drawdown | 0.3882 |
| cagr | -0.2780 |
| net_avg_win | 72.5937 |
| net_avg_loss | -96.1923 |
| avg_hold_time_bars | 30.1176 |
| exposure | 0.6400 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
