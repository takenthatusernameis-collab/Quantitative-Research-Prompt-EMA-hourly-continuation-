# EMA Hourly Continuation — LUMIA/USDT P144_200

**Symbol:** LUMIA/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 191 |
| net_profit_factor | 0.4732 |
| net_win_rate | 0.4660 |
| gross_profit_factor | 0.8522 |
| gross_win_rate | 0.4817 |
| sharpe_ratio | -3.6748 |
| sortino_ratio | -0.9623 |
| max_drawdown | 0.4953 |
| cagr | -0.3783 |
| net_avg_win | 48.5638 |
| net_avg_loss | -89.5574 |
| avg_hold_time_bars | 10.0157 |
| exposure | 0.1581 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
