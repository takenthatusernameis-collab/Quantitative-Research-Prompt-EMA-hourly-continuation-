# EMA Hourly Continuation — C98/USDT P20_144

**Symbol:** C98/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 256 |
| net_profit_factor | 0.6312 |
| net_win_rate | 0.4727 |
| gross_profit_factor | 0.8924 |
| gross_win_rate | 0.4766 |
| sharpe_ratio | -2.8999 |
| sortino_ratio | -0.8936 |
| max_drawdown | 0.4396 |
| cagr | -0.3386 |
| net_avg_win | 61.1491 |
| net_avg_loss | -86.8372 |
| avg_hold_time_bars | 27.1172 |
| exposure | 0.5785 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
