# EMA Hourly Continuation — SUPRA/USDT P20_89

**Symbol:** SUPRA/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 563 |
| net_profit_factor | 0.5728 |
| net_win_rate | 0.4263 |
| gross_profit_factor | 0.7807 |
| gross_win_rate | 0.4281 |
| sharpe_ratio | -6.1777 |
| sortino_ratio | -2.7934 |
| max_drawdown | 0.8465 |
| cagr | -0.7335 |
| net_avg_win | 46.7315 |
| net_avg_loss | -60.6241 |
| avg_hold_time_bars | 6.8277 |
| exposure | 0.3203 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
