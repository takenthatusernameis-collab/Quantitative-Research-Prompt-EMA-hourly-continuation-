# EMA Hourly Continuation — DAO/USDT P50_144

**Symbol:** DAO/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 403 |
| net_profit_factor | 0.2067 |
| net_win_rate | 0.3127 |
| gross_profit_factor | 0.3955 |
| gross_win_rate | 0.3226 |
| sharpe_ratio | -10.2337 |
| sortino_ratio | -3.9771 |
| max_drawdown | 0.9301 |
| cagr | -0.8561 |
| net_avg_win | 19.2256 |
| net_avg_loss | -42.3107 |
| avg_hold_time_bars | 8.7022 |
| exposure | 0.2923 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
