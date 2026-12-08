# EMA Hourly Continuation — MORPHO/USDT P21_144

**Symbol:** MORPHO/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 314 |
| net_profit_factor | 0.4810 |
| net_win_rate | 0.4268 |
| gross_profit_factor | 0.7351 |
| gross_win_rate | 0.4363 |
| sharpe_ratio | -5.0587 |
| sortino_ratio | -1.6962 |
| max_drawdown | 0.6860 |
| cagr | -0.5622 |
| net_avg_win | 46.8457 |
| net_avg_loss | -72.5070 |
| avg_hold_time_bars | 17.7229 |
| exposure | 0.4637 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
