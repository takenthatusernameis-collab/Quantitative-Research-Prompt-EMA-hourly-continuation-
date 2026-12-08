# EMA Hourly Continuation — GHX/USDT P20_144

**Symbol:** GHX/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 362 |
| net_profit_factor | 0.2747 |
| net_win_rate | 0.3398 |
| gross_profit_factor | 0.4598 |
| gross_win_rate | 0.3536 |
| sharpe_ratio | -8.5230 |
| sortino_ratio | -3.1028 |
| max_drawdown | 0.8793 |
| cagr | -0.7857 |
| net_avg_win | 27.0619 |
| net_avg_loss | -50.6946 |
| avg_hold_time_bars | 15.7210 |
| exposure | 0.4743 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
