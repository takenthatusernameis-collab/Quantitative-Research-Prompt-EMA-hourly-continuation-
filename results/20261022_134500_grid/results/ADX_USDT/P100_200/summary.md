# EMA Hourly Continuation — ADX/USDT P100_200

**Symbol:** ADX/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 202 |
| net_profit_factor | 0.6879 |
| net_win_rate | 0.5248 |
| gross_profit_factor | 1.1923 |
| gross_win_rate | 0.5446 |
| sharpe_ratio | -2.0912 |
| sortino_ratio | -0.5710 |
| max_drawdown | 0.3536 |
| cagr | -0.2392 |
| net_avg_win | 64.9342 |
| net_avg_loss | -104.2278 |
| avg_hold_time_bars | 9.6881 |
| exposure | 0.1631 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
