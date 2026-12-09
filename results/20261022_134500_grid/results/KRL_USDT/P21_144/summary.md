# EMA Hourly Continuation — KRL/USDT P21_144

**Symbol:** KRL/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 148 |
| net_profit_factor | 0.3386 |
| net_win_rate | 0.4459 |
| gross_profit_factor | 0.8692 |
| gross_win_rate | 0.4865 |
| sharpe_ratio | -4.8645 |
| sortino_ratio | -1.1031 |
| max_drawdown | 0.5945 |
| cagr | -0.4600 |
| net_avg_win | 44.2137 |
| net_avg_loss | -105.1032 |
| avg_hold_time_bars | 44.7973 |
| exposure | 0.5525 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
