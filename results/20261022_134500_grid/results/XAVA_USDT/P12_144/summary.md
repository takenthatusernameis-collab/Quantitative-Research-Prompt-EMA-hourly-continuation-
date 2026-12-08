# EMA Hourly Continuation — XAVA/USDT P12_144

**Symbol:** XAVA/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 201 |
| net_profit_factor | 0.4410 |
| net_win_rate | 0.4179 |
| gross_profit_factor | 0.7182 |
| gross_win_rate | 0.4279 |
| sharpe_ratio | -4.5755 |
| sortino_ratio | -1.2309 |
| max_drawdown | 0.6178 |
| cagr | -0.4580 |
| net_avg_win | 53.3308 |
| net_avg_loss | -86.8253 |
| avg_hold_time_bars | 41.7114 |
| exposure | 0.6987 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
