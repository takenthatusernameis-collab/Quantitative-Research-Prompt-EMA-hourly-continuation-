# EMA Hourly Continuation — WILD/USDT P12_200

**Symbol:** WILD/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 53 |
| net_profit_factor | 1.3728 |
| net_win_rate | 0.6226 |
| gross_profit_factor | 1.6427 |
| gross_win_rate | 0.6226 |
| sharpe_ratio | 0.9594 |
| sortino_ratio | 0.1411 |
| max_drawdown | 0.0548 |
| cagr | 0.0587 |
| net_avg_win | 90.6669 |
| net_avg_loss | -108.9740 |
| avg_hold_time_bars | 206.1509 |
| exposure | 0.9105 |

Decision label: exploratory signal


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
