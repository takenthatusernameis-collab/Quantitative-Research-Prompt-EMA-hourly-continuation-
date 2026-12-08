# EMA Hourly Continuation — F/USDT P89_144

**Symbol:** F/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 277 |
| net_profit_factor | 0.4663 |
| net_win_rate | 0.4332 |
| gross_profit_factor | 0.8401 |
| gross_win_rate | 0.4477 |
| sharpe_ratio | -5.3805 |
| sortino_ratio | -1.7148 |
| max_drawdown | 0.6771 |
| cagr | -0.5619 |
| net_avg_win | 49.3057 |
| net_avg_loss | -80.8122 |
| avg_hold_time_bars | 5.5307 |
| exposure | 0.1277 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
