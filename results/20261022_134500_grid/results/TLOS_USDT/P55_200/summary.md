# EMA Hourly Continuation — TLOS/USDT P55_200

**Symbol:** TLOS/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 150 |
| net_profit_factor | 0.5402 |
| net_win_rate | 0.4667 |
| gross_profit_factor | 0.9160 |
| gross_win_rate | 0.4867 |
| sharpe_ratio | -2.9551 |
| sortino_ratio | -0.6876 |
| max_drawdown | 0.4022 |
| cagr | -0.2860 |
| net_avg_win | 62.0274 |
| net_avg_loss | -100.4775 |
| avg_hold_time_bars | 23.1267 |
| exposure | 0.2891 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
