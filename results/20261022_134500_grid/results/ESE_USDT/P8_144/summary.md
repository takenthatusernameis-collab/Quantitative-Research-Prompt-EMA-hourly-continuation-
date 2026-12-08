# EMA Hourly Continuation — ESE/USDT P8_144

**Symbol:** ESE/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 447 |
| net_profit_factor | 0.6093 |
| net_win_rate | 0.4653 |
| gross_profit_factor | 0.8588 |
| gross_win_rate | 0.4698 |
| sharpe_ratio | -3.0775 |
| sortino_ratio | -0.9048 |
| max_drawdown | 0.7427 |
| cagr | -0.3589 |
| net_avg_win | 50.4179 |
| net_avg_loss | -72.0163 |
| avg_hold_time_bars | 37.4631 |
| exposure | 0.7612 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
