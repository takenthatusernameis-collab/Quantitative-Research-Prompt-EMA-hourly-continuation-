# EMA Hourly Continuation — BANANA/USDT P50_89

**Symbol:** BANANA/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 384 |
| net_profit_factor | 0.5872 |
| net_win_rate | 0.4818 |
| gross_profit_factor | 1.0350 |
| gross_win_rate | 0.5000 |
| sharpe_ratio | -4.7283 |
| sortino_ratio | -1.7812 |
| max_drawdown | 0.6865 |
| cagr | -0.5682 |
| net_avg_win | 52.7839 |
| net_avg_loss | -83.5617 |
| avg_hold_time_bars | 6.1875 |
| exposure | 0.1964 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
