# EMA Hourly Continuation — TT/USDT P89_144

**Symbol:** TT/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 773 |
| net_profit_factor | 0.2509 |
| net_win_rate | 0.2730 |
| gross_profit_factor | 0.5063 |
| gross_win_rate | 0.2872 |
| sharpe_ratio | -11.9331 |
| sortino_ratio | -4.7372 |
| max_drawdown | 0.9975 |
| cagr | -0.9064 |
| net_avg_win | 15.8366 |
| net_avg_loss | -23.6942 |
| avg_hold_time_bars | 6.0944 |
| exposure | 0.2132 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
