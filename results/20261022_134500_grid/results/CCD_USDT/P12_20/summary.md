# EMA Hourly Continuation — CCD/USDT P12_20

**Symbol:** CCD/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1144 |
| net_profit_factor | 0.0807 |
| net_win_rate | 0.2893 |
| gross_profit_factor | 0.6176 |
| gross_win_rate | 0.3767 |
| sharpe_ratio | -16.5069 |
| sortino_ratio | -8.2601 |
| max_drawdown | 1.0000 |
| cagr | -0.9909 |
| net_avg_win | 2.6507 |
| net_avg_loss | -13.3792 |
| avg_hold_time_bars | 3.3916 |
| exposure | 0.1756 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
