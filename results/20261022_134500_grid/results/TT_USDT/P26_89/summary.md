# EMA Hourly Continuation — TT/USDT P26_89

**Symbol:** TT/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 997 |
| net_profit_factor | 0.3502 |
| net_win_rate | 0.2919 |
| gross_profit_factor | 0.6081 |
| gross_win_rate | 0.3019 |
| sharpe_ratio | -12.4528 |
| sortino_ratio | -5.5677 |
| max_drawdown | 0.9990 |
| cagr | -0.9343 |
| net_avg_win | 18.5015 |
| net_avg_loss | -21.7755 |
| avg_hold_time_bars | 7.9769 |
| exposure | 0.3599 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
