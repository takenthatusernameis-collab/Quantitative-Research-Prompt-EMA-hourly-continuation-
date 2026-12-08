# EMA Hourly Continuation — QTUM/USDT P26_144

**Symbol:** QTUM/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 200 |
| net_profit_factor | 0.6214 |
| net_win_rate | 0.4800 |
| gross_profit_factor | 0.9707 |
| gross_win_rate | 0.4950 |
| sharpe_ratio | -2.6883 |
| sortino_ratio | -0.7321 |
| max_drawdown | 0.3820 |
| cagr | -0.2881 |
| net_avg_win | 63.6188 |
| net_avg_loss | -94.5089 |
| avg_hold_time_bars | 36.4150 |
| exposure | 0.6069 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
