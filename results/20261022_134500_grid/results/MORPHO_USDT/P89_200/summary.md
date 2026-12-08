# EMA Hourly Continuation — MORPHO/USDT P89_200

**Symbol:** MORPHO/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 241 |
| net_profit_factor | 0.6361 |
| net_win_rate | 0.5021 |
| gross_profit_factor | 1.0030 |
| gross_win_rate | 0.5062 |
| sharpe_ratio | -2.7923 |
| sortino_ratio | -0.8246 |
| max_drawdown | 0.4308 |
| cagr | -0.3282 |
| net_avg_win | 60.6721 |
| net_avg_loss | -96.1838 |
| avg_hold_time_bars | 9.9585 |
| exposure | 0.2000 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
