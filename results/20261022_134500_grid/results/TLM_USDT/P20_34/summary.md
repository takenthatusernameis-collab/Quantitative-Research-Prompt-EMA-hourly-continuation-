# EMA Hourly Continuation — TLM/USDT P20_34

**Symbol:** TLM/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 615 |
| net_profit_factor | 0.3008 |
| net_win_rate | 0.3805 |
| gross_profit_factor | 0.6575 |
| gross_win_rate | 0.4244 |
| sharpe_ratio | -11.1242 |
| sortino_ratio | -5.3007 |
| max_drawdown | 0.9754 |
| cagr | -0.9284 |
| net_avg_win | 17.9068 |
| net_avg_loss | -36.5572 |
| avg_hold_time_bars | 3.1756 |
| exposure | 0.1614 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
