# EMA Hourly Continuation — TT/USDT P12_55

**Symbol:** TT/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1165 |
| net_profit_factor | 0.3712 |
| net_win_rate | 0.3270 |
| gross_profit_factor | 0.6727 |
| gross_win_rate | 0.3322 |
| sharpe_ratio | -12.3288 |
| sortino_ratio | -5.9289 |
| max_drawdown | 0.9994 |
| cagr | -0.9467 |
| net_avg_win | 15.4851 |
| net_avg_loss | -20.2725 |
| avg_hold_time_bars | 8.1030 |
| exposure | 0.4272 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
