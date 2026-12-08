# EMA Hourly Continuation — TLM/USDT P55_100

**Symbol:** TLM/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 367 |
| net_profit_factor | 0.3815 |
| net_win_rate | 0.3951 |
| gross_profit_factor | 0.7068 |
| gross_win_rate | 0.4087 |
| sharpe_ratio | -7.5848 |
| sortino_ratio | -2.8039 |
| max_drawdown | 0.8429 |
| cagr | -0.7369 |
| net_avg_win | 35.8130 |
| net_avg_loss | -61.3101 |
| avg_hold_time_bars | 5.4469 |
| exposure | 0.1652 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
