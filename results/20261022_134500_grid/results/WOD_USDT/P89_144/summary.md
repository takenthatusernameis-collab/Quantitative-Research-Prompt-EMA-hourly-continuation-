# EMA Hourly Continuation — WOD/USDT P89_144

**Symbol:** WOD/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 288 |
| net_profit_factor | 0.3398 |
| net_win_rate | 0.3924 |
| gross_profit_factor | 0.7103 |
| gross_win_rate | 0.4132 |
| sharpe_ratio | -6.4557 |
| sortino_ratio | -2.0764 |
| max_drawdown | 0.7596 |
| cagr | -0.6447 |
| net_avg_win | 34.5054 |
| net_avg_loss | -65.5772 |
| avg_hold_time_bars | 6.3160 |
| exposure | 0.1516 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
