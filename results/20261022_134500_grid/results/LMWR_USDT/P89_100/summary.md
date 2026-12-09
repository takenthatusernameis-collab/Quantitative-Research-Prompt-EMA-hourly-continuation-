# EMA Hourly Continuation — LMWR/USDT P89_100

**Symbol:** LMWR/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 406 |
| net_profit_factor | 0.2684 |
| net_win_rate | 0.4089 |
| gross_profit_factor | 0.7117 |
| gross_win_rate | 0.4507 |
| sharpe_ratio | -9.4987 |
| sortino_ratio | -3.6778 |
| max_drawdown | 0.9304 |
| cagr | -0.8562 |
| net_avg_win | 20.5500 |
| net_avg_loss | -52.9559 |
| avg_hold_time_bars | 3.7783 |
| exposure | 0.1278 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
