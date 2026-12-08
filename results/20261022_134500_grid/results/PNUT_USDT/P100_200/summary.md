# EMA Hourly Continuation — PNUT/USDT P100_200

**Symbol:** PNUT/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 245 |
| net_profit_factor | 0.4430 |
| net_win_rate | 0.3959 |
| gross_profit_factor | 0.7189 |
| gross_win_rate | 0.4122 |
| sharpe_ratio | -5.4281 |
| sortino_ratio | -1.6105 |
| max_drawdown | 0.6710 |
| cagr | -0.5438 |
| net_avg_win | 54.2588 |
| net_avg_loss | -80.2719 |
| avg_hold_time_bars | 9.9959 |
| exposure | 0.2024 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
