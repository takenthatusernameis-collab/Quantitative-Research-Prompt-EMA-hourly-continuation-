# EMA Hourly Continuation — TLM/USDT P8_50

**Symbol:** TLM/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 644 |
| net_profit_factor | 0.3862 |
| net_win_rate | 0.3991 |
| gross_profit_factor | 0.6529 |
| gross_win_rate | 0.4161 |
| sharpe_ratio | -9.0112 |
| sortino_ratio | -4.3197 |
| max_drawdown | 0.9484 |
| cagr | -0.8798 |
| net_avg_win | 23.1742 |
| net_avg_loss | -39.8443 |
| avg_hold_time_bars | 8.1863 |
| exposure | 0.4357 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
