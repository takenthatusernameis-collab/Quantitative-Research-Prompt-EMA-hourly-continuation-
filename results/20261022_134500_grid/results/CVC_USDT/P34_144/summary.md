# EMA Hourly Continuation — CVC/USDT P34_144

**Symbol:** CVC/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 246 |
| net_profit_factor | 0.6124 |
| net_win_rate | 0.4837 |
| gross_profit_factor | 0.9045 |
| gross_win_rate | 0.4837 |
| sharpe_ratio | -3.0920 |
| sortino_ratio | -0.9280 |
| max_drawdown | 0.4745 |
| cagr | -0.3580 |
| net_avg_win | 60.4015 |
| net_avg_loss | -92.4248 |
| avg_hold_time_bars | 18.4675 |
| exposure | 0.3786 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
