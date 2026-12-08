# EMA Hourly Continuation — POND/USDT P21_50

**Symbol:** POND/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 603 |
| net_profit_factor | 0.3254 |
| net_win_rate | 0.3449 |
| gross_profit_factor | 0.6613 |
| gross_win_rate | 0.3615 |
| sharpe_ratio | -11.4332 |
| sortino_ratio | -5.3661 |
| max_drawdown | 0.9745 |
| cagr | -0.9300 |
| net_avg_win | 22.5808 |
| net_avg_loss | -36.5445 |
| avg_hold_time_bars | 4.8358 |
| exposure | 0.2430 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
