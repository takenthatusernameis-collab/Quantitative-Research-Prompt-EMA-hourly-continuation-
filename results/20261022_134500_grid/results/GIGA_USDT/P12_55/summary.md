# EMA Hourly Continuation — GIGA/USDT P12_55

**Symbol:** GIGA/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 594 |
| net_profit_factor | 0.6031 |
| net_win_rate | 0.4310 |
| gross_profit_factor | 0.8654 |
| gross_win_rate | 0.4411 |
| sharpe_ratio | -6.4129 |
| sortino_ratio | -2.9825 |
| max_drawdown | 0.8596 |
| cagr | -0.7521 |
| net_avg_win | 50.7072 |
| net_avg_loss | -63.6805 |
| avg_hold_time_bars | 7.7003 |
| exposure | 0.3780 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
