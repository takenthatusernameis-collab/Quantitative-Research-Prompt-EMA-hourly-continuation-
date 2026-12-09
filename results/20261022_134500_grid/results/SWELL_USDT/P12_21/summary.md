# EMA Hourly Continuation — SWELL/USDT P12_21

**Symbol:** SWELL/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 743 |
| net_profit_factor | 0.3555 |
| net_win_rate | 0.3769 |
| gross_profit_factor | 0.7760 |
| gross_win_rate | 0.3984 |
| sharpe_ratio | -12.5592 |
| sortino_ratio | -6.5746 |
| max_drawdown | 0.9887 |
| cagr | -0.9617 |
| net_avg_win | 19.4719 |
| net_avg_loss | -33.1259 |
| avg_hold_time_bars | 3.4334 |
| exposure | 0.2126 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
