# EMA Hourly Continuation — QTUM/USDT P20_200

**Symbol:** QTUM/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 132 |
| net_profit_factor | 0.7974 |
| net_win_rate | 0.5227 |
| gross_profit_factor | 1.1289 |
| gross_win_rate | 0.5303 |
| sharpe_ratio | -1.0670 |
| sortino_ratio | -0.2349 |
| max_drawdown | 0.2400 |
| cagr | -0.1070 |
| net_avg_win | 81.8734 |
| net_avg_loss | -112.4591 |
| avg_hold_time_bars | 68.0076 |
| exposure | 0.7481 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
