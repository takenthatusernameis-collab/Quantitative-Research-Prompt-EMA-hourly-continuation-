# EMA Hourly Continuation — GIGA/USDT P12_89

**Symbol:** GIGA/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 445 |
| net_profit_factor | 0.6563 |
| net_win_rate | 0.4517 |
| gross_profit_factor | 0.9176 |
| gross_win_rate | 0.4607 |
| sharpe_ratio | -4.5920 |
| sortino_ratio | -1.8422 |
| max_drawdown | 0.7143 |
| cagr | -0.5804 |
| net_avg_win | 66.3743 |
| net_avg_loss | -83.3084 |
| avg_hold_time_bars | 14.0270 |
| exposure | 0.5159 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
