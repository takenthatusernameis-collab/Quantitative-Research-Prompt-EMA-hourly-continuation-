# EMA Hourly Continuation — TT/USDT P26_100

**Symbol:** TT/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 955 |
| net_profit_factor | 0.3732 |
| net_win_rate | 0.2974 |
| gross_profit_factor | 0.6252 |
| gross_win_rate | 0.3079 |
| sharpe_ratio | -11.7116 |
| sortino_ratio | -5.1163 |
| max_drawdown | 0.9982 |
| cagr | -0.9167 |
| net_avg_win | 20.9219 |
| net_avg_loss | -23.7301 |
| avg_hold_time_bars | 8.8168 |
| exposure | 0.3810 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
