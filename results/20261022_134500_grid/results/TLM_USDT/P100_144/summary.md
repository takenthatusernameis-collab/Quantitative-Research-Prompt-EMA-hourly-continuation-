# EMA Hourly Continuation — TLM/USDT P100_144

**Symbol:** TLM/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 326 |
| net_profit_factor | 0.4244 |
| net_win_rate | 0.4448 |
| gross_profit_factor | 0.8725 |
| gross_win_rate | 0.4632 |
| sharpe_ratio | -6.2504 |
| sortino_ratio | -2.1500 |
| max_drawdown | 0.7741 |
| cagr | -0.6528 |
| net_avg_win | 39.0580 |
| net_avg_loss | -73.7209 |
| avg_hold_time_bars | 4.5982 |
| exposure | 0.1239 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
