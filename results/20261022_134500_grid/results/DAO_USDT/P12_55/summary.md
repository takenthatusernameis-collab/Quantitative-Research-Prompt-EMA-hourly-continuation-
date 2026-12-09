# EMA Hourly Continuation — DAO/USDT P12_55

**Symbol:** DAO/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 787 |
| net_profit_factor | 0.2192 |
| net_win_rate | 0.2935 |
| gross_profit_factor | 0.4245 |
| gross_win_rate | 0.3100 |
| sharpe_ratio | -15.5887 |
| sortino_ratio | -8.4460 |
| max_drawdown | 0.9970 |
| cagr | -0.9853 |
| net_avg_win | 12.1136 |
| net_avg_loss | -22.9627 |
| avg_hold_time_bars | 6.5388 |
| exposure | 0.4288 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
