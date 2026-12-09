# EMA Hourly Continuation — PRCL/USDT P34_144

**Symbol:** PRCL/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 401 |
| net_profit_factor | 0.5861 |
| net_win_rate | 0.4264 |
| gross_profit_factor | 0.8443 |
| gross_win_rate | 0.4339 |
| sharpe_ratio | -5.7693 |
| sortino_ratio | -2.1616 |
| max_drawdown | 0.8156 |
| cagr | -0.6560 |
| net_avg_win | 63.8419 |
| net_avg_loss | -80.9824 |
| avg_hold_time_bars | 10.9052 |
| exposure | 0.3614 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
