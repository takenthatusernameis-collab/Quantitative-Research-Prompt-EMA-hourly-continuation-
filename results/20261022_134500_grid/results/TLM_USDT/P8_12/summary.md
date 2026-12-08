# EMA Hourly Continuation — TLM/USDT P8_12

**Symbol:** TLM/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 945 |
| net_profit_factor | 0.2418 |
| net_win_rate | 0.3429 |
| gross_profit_factor | 0.6860 |
| gross_win_rate | 0.3852 |
| sharpe_ratio | -17.5791 |
| sortino_ratio | -10.5032 |
| max_drawdown | 0.9995 |
| cagr | -0.9960 |
| net_avg_win | 9.8373 |
| net_avg_loss | -21.2276 |
| avg_hold_time_bars | 2.5407 |
| exposure | 0.1984 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
