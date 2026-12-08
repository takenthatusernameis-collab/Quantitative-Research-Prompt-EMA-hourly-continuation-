# EMA Hourly Continuation — PNUT/USDT P20_34

**Symbol:** PNUT/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 624 |
| net_profit_factor | 0.4215 |
| net_win_rate | 0.4231 |
| gross_profit_factor | 0.9138 |
| gross_win_rate | 0.4567 |
| sharpe_ratio | -9.8526 |
| sortino_ratio | -4.7164 |
| max_drawdown | 0.9623 |
| cagr | -0.9047 |
| net_avg_win | 26.5200 |
| net_avg_loss | -46.1441 |
| avg_hold_time_bars | 3.2933 |
| exposure | 0.1698 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
