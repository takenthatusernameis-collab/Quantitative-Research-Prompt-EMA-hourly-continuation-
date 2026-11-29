# EMA Hourly Continuation — TT/USDT P50_100

**Symbol:** TT/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 929 |
| net_profit_factor | 0.3173 |
| net_win_rate | 0.2863 |
| gross_profit_factor | 0.6151 |
| gross_win_rate | 0.2992 |
| sharpe_ratio | -12.4990 |
| sortino_ratio | -5.4132 |
| max_drawdown | 0.9989 |
| cagr | -0.9317 |
| net_avg_win | 17.4526 |
| net_avg_loss | -22.0677 |
| avg_hold_time_bars | 6.0797 |
| exposure | 0.2556 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
