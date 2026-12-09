# EMA Hourly Continuation — LMWR/USDT P55_144

**Symbol:** LMWR/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 340 |
| net_profit_factor | 0.4139 |
| net_win_rate | 0.4088 |
| gross_profit_factor | 0.6379 |
| gross_win_rate | 0.4206 |
| sharpe_ratio | -5.8867 |
| sortino_ratio | -2.0711 |
| max_drawdown | 0.7664 |
| cagr | -0.6279 |
| net_avg_win | 37.6953 |
| net_avg_loss | -62.9770 |
| avg_hold_time_bars | 11.2000 |
| exposure | 0.3173 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
