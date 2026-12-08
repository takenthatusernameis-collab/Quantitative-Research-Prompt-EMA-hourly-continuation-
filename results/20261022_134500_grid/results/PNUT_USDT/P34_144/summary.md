# EMA Hourly Continuation — PNUT/USDT P34_144

**Symbol:** PNUT/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 279 |
| net_profit_factor | 0.6988 |
| net_win_rate | 0.4839 |
| gross_profit_factor | 0.9887 |
| gross_win_rate | 0.4875 |
| sharpe_ratio | -2.8374 |
| sortino_ratio | -0.9029 |
| max_drawdown | 0.5049 |
| cagr | -0.3478 |
| net_avg_win | 76.5928 |
| net_avg_loss | -102.7628 |
| avg_hold_time_bars | 18.4409 |
| exposure | 0.4252 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
