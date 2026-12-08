# EMA Hourly Continuation — KAIA/USDT P20_144

**Symbol:** KAIA/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 284 |
| net_profit_factor | 0.4914 |
| net_win_rate | 0.4437 |
| gross_profit_factor | 0.8504 |
| gross_win_rate | 0.4472 |
| sharpe_ratio | -5.1071 |
| sortino_ratio | -1.6399 |
| max_drawdown | 0.6874 |
| cagr | -0.5505 |
| net_avg_win | 51.2596 |
| net_avg_loss | -83.1946 |
| avg_hold_time_bars | 24.2218 |
| exposure | 0.5686 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
