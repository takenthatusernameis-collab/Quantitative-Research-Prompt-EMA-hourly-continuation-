# EMA Hourly Continuation — ACS/USDT P8_55

**Symbol:** ACS/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 662 |
| net_profit_factor | 0.2868 |
| net_win_rate | 0.3444 |
| gross_profit_factor | 0.5152 |
| gross_win_rate | 0.3550 |
| sharpe_ratio | -12.2747 |
| sortino_ratio | -6.0097 |
| max_drawdown | 0.9845 |
| cagr | -0.9510 |
| net_avg_win | 17.3622 |
| net_avg_loss | -31.8046 |
| avg_hold_time_bars | 9.2915 |
| exposure | 0.5084 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
