# EMA Hourly Continuation — CHILLGUY/USDT P50_55

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 474 |
| net_profit_factor | 0.2657 |
| net_win_rate | 0.3671 |
| gross_profit_factor | 0.7191 |
| gross_win_rate | 0.4198 |
| sharpe_ratio | -11.0978 |
| sortino_ratio | -4.7072 |
| max_drawdown | 0.9646 |
| cagr | -0.9119 |
| net_avg_win | 20.0509 |
| net_avg_loss | -43.7672 |
| avg_hold_time_bars | 2.0886 |
| exposure | 0.0825 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
