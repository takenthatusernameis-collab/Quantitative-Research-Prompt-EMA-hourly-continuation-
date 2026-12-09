# EMA Hourly Continuation — GHX/USDT P34_144

**Symbol:** GHX/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 345 |
| net_profit_factor | 0.2461 |
| net_win_rate | 0.3188 |
| gross_profit_factor | 0.4047 |
| gross_win_rate | 0.3217 |
| sharpe_ratio | -9.0780 |
| sortino_ratio | -3.2406 |
| max_drawdown | 0.8896 |
| cagr | -0.7990 |
| net_avg_win | 26.3829 |
| net_avg_loss | -50.1771 |
| avg_hold_time_bars | 12.6058 |
| exposure | 0.3624 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
