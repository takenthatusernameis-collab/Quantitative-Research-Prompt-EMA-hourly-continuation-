# EMA Hourly Continuation — ALEPH/USDT P34_50

**Symbol:** ALEPH/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 390 |
| net_profit_factor | 0.2403 |
| net_win_rate | 0.3538 |
| gross_profit_factor | 0.6507 |
| gross_win_rate | 0.4179 |
| sharpe_ratio | -10.0016 |
| sortino_ratio | -3.8289 |
| max_drawdown | 0.9322 |
| cagr | -0.8598 |
| net_avg_win | 21.3724 |
| net_avg_loss | -48.6971 |
| avg_hold_time_bars | 4.2615 |
| exposure | 0.1385 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
