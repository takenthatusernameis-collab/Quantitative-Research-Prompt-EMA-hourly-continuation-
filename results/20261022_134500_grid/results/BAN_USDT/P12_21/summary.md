# EMA Hourly Continuation — BAN/USDT P12_21

**Symbol:** BAN/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 771 |
| net_profit_factor | 0.3229 |
| net_win_rate | 0.3671 |
| gross_profit_factor | 0.7647 |
| gross_win_rate | 0.4254 |
| sharpe_ratio | -14.0274 |
| sortino_ratio | -7.5235 |
| max_drawdown | 0.9951 |
| cagr | -0.9792 |
| net_avg_win | 16.7652 |
| net_avg_loss | -30.1128 |
| avg_hold_time_bars | 2.9403 |
| exposure | 0.1889 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
