# EMA Hourly Continuation — STORJ/USDT P20_100

**Symbol:** STORJ/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 381 |
| net_profit_factor | 0.4150 |
| net_win_rate | 0.4121 |
| gross_profit_factor | 0.6929 |
| gross_win_rate | 0.4173 |
| sharpe_ratio | -6.3360 |
| sortino_ratio | -2.3479 |
| max_drawdown | 0.7914 |
| cagr | -0.6768 |
| net_avg_win | 35.5627 |
| net_avg_loss | -60.0653 |
| avg_hold_time_bars | 14.4567 |
| exposure | 0.4590 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
