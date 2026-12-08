# EMA Hourly Continuation — DMTR/USDT P55_144

**Symbol:** DMTR/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 233 |
| net_profit_factor | 0.5430 |
| net_win_rate | 0.4678 |
| gross_profit_factor | 0.8531 |
| gross_win_rate | 0.4764 |
| sharpe_ratio | -3.4791 |
| sortino_ratio | -1.0186 |
| max_drawdown | 0.5176 |
| cagr | -0.3802 |
| net_avg_win | 52.3933 |
| net_avg_loss | -84.8170 |
| avg_hold_time_bars | 9.9785 |
| exposure | 0.1938 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
