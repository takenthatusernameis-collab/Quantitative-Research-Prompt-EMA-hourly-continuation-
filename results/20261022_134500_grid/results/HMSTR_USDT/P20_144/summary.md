# EMA Hourly Continuation — HMSTR/USDT P20_144

**Symbol:** HMSTR/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 285 |
| net_profit_factor | 0.6720 |
| net_win_rate | 0.5053 |
| gross_profit_factor | 1.0203 |
| gross_win_rate | 0.5053 |
| sharpe_ratio | -2.8979 |
| sortino_ratio | -0.9248 |
| max_drawdown | 0.4891 |
| cagr | -0.3633 |
| net_avg_win | 65.6294 |
| net_avg_loss | -99.7337 |
| avg_hold_time_bars | 24.4351 |
| exposure | 0.5803 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
