# EMA Hourly Continuation — BRISE/USDT P12_144

**Symbol:** BRISE/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 423 |
| net_profit_factor | 0.4175 |
| net_win_rate | 0.3641 |
| gross_profit_factor | 0.6038 |
| gross_win_rate | 0.3641 |
| sharpe_ratio | -7.6408 |
| sortino_ratio | -3.0141 |
| max_drawdown | 0.8662 |
| cagr | -0.7572 |
| net_avg_win | 39.8487 |
| net_avg_loss | -54.6397 |
| avg_hold_time_bars | 17.7683 |
| exposure | 0.6263 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
