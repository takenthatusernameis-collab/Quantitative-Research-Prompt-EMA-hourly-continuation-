# EMA Hourly Continuation — PNUT/USDT P20_89

**Symbol:** PNUT/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 427 |
| net_profit_factor | 0.4567 |
| net_win_rate | 0.3934 |
| gross_profit_factor | 0.7327 |
| gross_win_rate | 0.4075 |
| sharpe_ratio | -7.2198 |
| sortino_ratio | -2.8049 |
| max_drawdown | 0.8531 |
| cagr | -0.7507 |
| net_avg_win | 42.6846 |
| net_avg_loss | -60.6264 |
| avg_hold_time_bars | 11.3794 |
| exposure | 0.4016 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
