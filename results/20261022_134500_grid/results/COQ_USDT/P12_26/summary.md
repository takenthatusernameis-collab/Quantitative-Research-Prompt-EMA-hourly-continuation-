# EMA Hourly Continuation — COQ/USDT P12_26

**Symbol:** COQ/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 896 |
| net_profit_factor | 0.4032 |
| net_win_rate | 0.3359 |
| gross_profit_factor | 0.6983 |
| gross_win_rate | 0.3371 |
| sharpe_ratio | -14.7359 |
| sortino_ratio | -8.4895 |
| max_drawdown | 0.9968 |
| cagr | -0.9848 |
| net_avg_win | 22.3739 |
| net_avg_loss | -28.0710 |
| avg_hold_time_bars | 2.8058 |
| exposure | 0.2095 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
