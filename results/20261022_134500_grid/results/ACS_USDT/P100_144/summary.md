# EMA Hourly Continuation — ACS/USDT P100_144

**Symbol:** ACS/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 372 |
| net_profit_factor | 0.2258 |
| net_win_rate | 0.3145 |
| gross_profit_factor | 0.4344 |
| gross_win_rate | 0.3306 |
| sharpe_ratio | -10.4382 |
| sortino_ratio | -3.9004 |
| max_drawdown | 0.9328 |
| cagr | -0.8584 |
| net_avg_win | 23.2462 |
| net_avg_loss | -47.2455 |
| avg_hold_time_bars | 5.3548 |
| exposure | 0.1646 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
