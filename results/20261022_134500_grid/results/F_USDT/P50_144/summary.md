# EMA Hourly Continuation — F/USDT P50_144

**Symbol:** F/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 277 |
| net_profit_factor | 0.5360 |
| net_win_rate | 0.4332 |
| gross_profit_factor | 0.8391 |
| gross_win_rate | 0.4477 |
| sharpe_ratio | -4.7130 |
| sortino_ratio | -1.4872 |
| max_drawdown | 0.6308 |
| cagr | -0.5168 |
| net_avg_win | 60.7270 |
| net_avg_loss | -86.5913 |
| avg_hold_time_bars | 13.4404 |
| exposure | 0.3103 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
