# EMA Hourly Continuation — TLM/USDT P8_144

**Symbol:** TLM/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 400 |
| net_profit_factor | 0.4765 |
| net_win_rate | 0.4125 |
| gross_profit_factor | 0.7437 |
| gross_win_rate | 0.4250 |
| sharpe_ratio | -5.9590 |
| sortino_ratio | -2.2408 |
| max_drawdown | 0.7831 |
| cagr | -0.6616 |
| net_avg_win | 42.8141 |
| net_avg_loss | -63.0858 |
| avg_hold_time_bars | 19.4150 |
| exposure | 0.6419 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
