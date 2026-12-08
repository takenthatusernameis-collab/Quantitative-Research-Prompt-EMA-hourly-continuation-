# EMA Hourly Continuation — F/USDT P8_144

**Symbol:** F/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 298 |
| net_profit_factor | 0.6849 |
| net_win_rate | 0.4832 |
| gross_profit_factor | 0.9819 |
| gross_win_rate | 0.4899 |
| sharpe_ratio | -2.9261 |
| sortino_ratio | -0.9608 |
| max_drawdown | 0.5111 |
| cagr | -0.3691 |
| net_avg_win | 70.6442 |
| net_avg_loss | -96.4435 |
| avg_hold_time_bars | 29.5738 |
| exposure | 0.7344 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
