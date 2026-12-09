# EMA Hourly Continuation — KRL/USDT P100_200

**Symbol:** KRL/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 113 |
| net_profit_factor | 0.2479 |
| net_win_rate | 0.4159 |
| gross_profit_factor | 0.8795 |
| gross_win_rate | 0.4690 |
| sharpe_ratio | -5.6382 |
| sortino_ratio | -1.1586 |
| max_drawdown | 0.6185 |
| cagr | -0.4936 |
| net_avg_win | 42.5130 |
| net_avg_loss | -122.1321 |
| avg_hold_time_bars | 22.9115 |
| exposure | 0.2157 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
