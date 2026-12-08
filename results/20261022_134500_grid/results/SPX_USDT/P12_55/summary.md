# EMA Hourly Continuation — SPX/USDT P12_55

**Symbol:** SPX/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 588 |
| net_profit_factor | 0.6571 |
| net_win_rate | 0.4779 |
| gross_profit_factor | 0.9600 |
| gross_win_rate | 0.4847 |
| sharpe_ratio | -4.7683 |
| sortino_ratio | -2.2057 |
| max_drawdown | 0.7728 |
| cagr | -0.6452 |
| net_avg_win | 51.8844 |
| net_avg_loss | -72.2778 |
| avg_hold_time_bars | 7.3350 |
| exposure | 0.3565 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
