# EMA Hourly Continuation — TLM/USDT P12_34

**Symbol:** TLM/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 662 |
| net_profit_factor | 0.4005 |
| net_win_rate | 0.3897 |
| gross_profit_factor | 0.7438 |
| gross_win_rate | 0.4215 |
| sharpe_ratio | -10.1424 |
| sortino_ratio | -4.9745 |
| max_drawdown | 0.9692 |
| cagr | -0.9116 |
| net_avg_win | 24.9847 |
| net_avg_loss | -39.8392 |
| avg_hold_time_bars | 4.9381 |
| exposure | 0.2702 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
