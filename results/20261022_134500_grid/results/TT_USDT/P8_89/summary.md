# EMA Hourly Continuation — TT/USDT P8_89

**Symbol:** TT/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 937 |
| net_profit_factor | 0.4641 |
| net_win_rate | 0.3479 |
| gross_profit_factor | 0.7516 |
| gross_win_rate | 0.3607 |
| sharpe_ratio | -9.4944 |
| sortino_ratio | -4.0744 |
| max_drawdown | 0.9937 |
| cagr | -0.8604 |
| net_avg_win | 26.3824 |
| net_avg_loss | -30.3290 |
| avg_hold_time_bars | 14.7022 |
| exposure | 0.6234 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
