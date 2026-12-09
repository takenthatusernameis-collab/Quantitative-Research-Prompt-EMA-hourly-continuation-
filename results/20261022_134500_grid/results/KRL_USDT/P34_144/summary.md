# EMA Hourly Continuation — KRL/USDT P34_144

**Symbol:** KRL/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 145 |
| net_profit_factor | 0.2700 |
| net_win_rate | 0.4138 |
| gross_profit_factor | 0.7789 |
| gross_win_rate | 0.4483 |
| sharpe_ratio | -5.9909 |
| sortino_ratio | -1.3920 |
| max_drawdown | 0.6740 |
| cagr | -0.5464 |
| net_avg_win | 40.7597 |
| net_avg_loss | -106.5777 |
| avg_hold_time_bars | 36.9655 |
| exposure | 0.4467 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
