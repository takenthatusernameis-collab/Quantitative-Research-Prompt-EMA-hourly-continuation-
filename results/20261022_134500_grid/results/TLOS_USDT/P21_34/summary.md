# EMA Hourly Continuation — TLOS/USDT P21_34

**Symbol:** TLOS/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 435 |
| net_profit_factor | 0.2604 |
| net_win_rate | 0.3402 |
| gross_profit_factor | 0.8684 |
| gross_win_rate | 0.4046 |
| sharpe_ratio | -12.7371 |
| sortino_ratio | -5.3101 |
| max_drawdown | 0.9815 |
| cagr | -0.9457 |
| net_avg_win | 23.3443 |
| net_avg_loss | -46.2371 |
| avg_hold_time_bars | 3.7310 |
| exposure | 0.1353 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
