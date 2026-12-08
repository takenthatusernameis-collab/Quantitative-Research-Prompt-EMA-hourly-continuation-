# EMA Hourly Continuation — SYRUP/USDT P8_200

**Symbol:** SYRUP/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 185 |
| net_profit_factor | 0.8164 |
| net_win_rate | 0.5189 |
| gross_profit_factor | 1.0925 |
| gross_win_rate | 0.5243 |
| sharpe_ratio | -1.0480 |
| sortino_ratio | -0.2742 |
| max_drawdown | 0.2364 |
| cagr | -0.1212 |
| net_avg_win | 75.7035 |
| net_avg_loss | -100.0187 |
| avg_hold_time_bars | 53.6378 |
| exposure | 0.8202 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
