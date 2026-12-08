# EMA Hourly Continuation — PONKE/USDT P20_144

**Symbol:** PONKE/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 330 |
| net_profit_factor | 0.5565 |
| net_win_rate | 0.4242 |
| gross_profit_factor | 0.8199 |
| gross_win_rate | 0.4303 |
| sharpe_ratio | -5.0753 |
| sortino_ratio | -1.7230 |
| max_drawdown | 0.7040 |
| cagr | -0.5731 |
| net_avg_win | 61.9728 |
| net_avg_loss | -82.0509 |
| avg_hold_time_bars | 22.1242 |
| exposure | 0.6035 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
