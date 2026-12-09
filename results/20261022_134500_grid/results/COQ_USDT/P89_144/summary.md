# EMA Hourly Continuation — COQ/USDT P89_144

**Symbol:** COQ/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 330 |
| net_profit_factor | 0.3528 |
| net_win_rate | 0.3394 |
| gross_profit_factor | 0.5177 |
| gross_win_rate | 0.3424 |
| sharpe_ratio | -7.6827 |
| sortino_ratio | -2.6695 |
| max_drawdown | 0.8303 |
| cagr | -0.7230 |
| net_avg_win | 40.2784 |
| net_avg_loss | -58.6613 |
| avg_hold_time_bars | 4.7000 |
| exposure | 0.1293 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
