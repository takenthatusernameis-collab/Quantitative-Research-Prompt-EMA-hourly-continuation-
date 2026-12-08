# EMA Hourly Continuation — GIGA/USDT P12_50

**Symbol:** GIGA/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 619 |
| net_profit_factor | 0.5631 |
| net_win_rate | 0.4168 |
| gross_profit_factor | 0.8412 |
| gross_win_rate | 0.4281 |
| sharpe_ratio | -7.5475 |
| sortino_ratio | -3.5577 |
| max_drawdown | 0.9082 |
| cagr | -0.8179 |
| net_avg_win | 45.2033 |
| net_avg_loss | -57.3716 |
| avg_hold_time_bars | 7.0404 |
| exposure | 0.3602 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
