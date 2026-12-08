# EMA Hourly Continuation — ACS/USDT P26_144

**Symbol:** ACS/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 427 |
| net_profit_factor | 0.3453 |
| net_win_rate | 0.3466 |
| gross_profit_factor | 0.5237 |
| gross_win_rate | 0.3583 |
| sharpe_ratio | -8.7608 |
| sortino_ratio | -3.4327 |
| max_drawdown | 0.9011 |
| cagr | -0.8117 |
| net_avg_win | 32.0776 |
| net_avg_loss | -49.2860 |
| avg_hold_time_bars | 13.5925 |
| exposure | 0.4797 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
