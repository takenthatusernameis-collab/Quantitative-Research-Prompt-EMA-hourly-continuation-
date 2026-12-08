# EMA Hourly Continuation — PONKE/USDT P20_89

**Symbol:** PONKE/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 518 |
| net_profit_factor | 0.5059 |
| net_win_rate | 0.3880 |
| gross_profit_factor | 0.7820 |
| gross_win_rate | 0.3938 |
| sharpe_ratio | -7.9216 |
| sortino_ratio | -3.4072 |
| max_drawdown | 0.8973 |
| cagr | -0.8063 |
| net_avg_win | 45.6690 |
| net_avg_loss | -57.2337 |
| avg_hold_time_bars | 9.3166 |
| exposure | 0.3989 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
