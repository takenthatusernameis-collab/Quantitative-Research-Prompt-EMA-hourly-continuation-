# EMA Hourly Continuation — KRL/USDT P12_26

**Symbol:** KRL/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 372 |
| net_profit_factor | 0.1425 |
| net_win_rate | 0.2661 |
| gross_profit_factor | 0.8006 |
| gross_win_rate | 0.4247 |
| sharpe_ratio | -14.1658 |
| sortino_ratio | -5.8619 |
| max_drawdown | 0.9887 |
| cagr | -0.9619 |
| net_avg_win | 16.5926 |
| net_avg_loss | -42.2309 |
| avg_hold_time_bars | 10.1613 |
| exposure | 0.3150 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
