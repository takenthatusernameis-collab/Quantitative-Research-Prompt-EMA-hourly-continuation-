# EMA Hourly Continuation — DRIFT/USDT P55_144

**Symbol:** DRIFT/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 234 |
| net_profit_factor | 0.6197 |
| net_win_rate | 0.4573 |
| gross_profit_factor | 0.9076 |
| gross_win_rate | 0.4744 |
| sharpe_ratio | -3.1780 |
| sortino_ratio | -0.9294 |
| max_drawdown | 0.4831 |
| cagr | -0.3547 |
| net_avg_win | 68.7008 |
| net_avg_loss | -93.4080 |
| avg_hold_time_bars | 15.9444 |
| exposure | 0.3109 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
