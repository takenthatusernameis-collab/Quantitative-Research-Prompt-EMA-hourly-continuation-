# EMA Hourly Continuation — GODS/USDT P100_200

**Symbol:** GODS/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 193 |
| net_profit_factor | 0.6091 |
| net_win_rate | 0.4922 |
| gross_profit_factor | 1.0205 |
| gross_win_rate | 0.5130 |
| sharpe_ratio | -2.5835 |
| sortino_ratio | -0.6843 |
| max_drawdown | 0.3814 |
| cagr | -0.2784 |
| net_avg_win | 59.1173 |
| net_avg_loss | -94.0840 |
| avg_hold_time_bars | 12.3005 |
| exposure | 0.1978 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
