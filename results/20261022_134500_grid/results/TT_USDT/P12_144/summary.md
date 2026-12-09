# EMA Hourly Continuation — TT/USDT P12_144

**Symbol:** TT/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 782 |
| net_profit_factor | 0.4429 |
| net_win_rate | 0.3491 |
| gross_profit_factor | 0.6793 |
| gross_win_rate | 0.3529 |
| sharpe_ratio | -8.3957 |
| sortino_ratio | -3.2805 |
| max_drawdown | 0.9828 |
| cagr | -0.7954 |
| net_avg_win | 28.5857 |
| net_avg_loss | -34.6194 |
| avg_hold_time_bars | 17.5141 |
| exposure | 0.6198 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
