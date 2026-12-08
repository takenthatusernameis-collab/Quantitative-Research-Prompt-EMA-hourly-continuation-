# EMA Hourly Continuation — BANANA/USDT P12_100

**Symbol:** BANANA/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 332 |
| net_profit_factor | 0.6636 |
| net_win_rate | 0.5000 |
| gross_profit_factor | 1.0093 |
| gross_win_rate | 0.5060 |
| sharpe_ratio | -3.1500 |
| sortino_ratio | -1.0922 |
| max_drawdown | 0.5387 |
| cagr | -0.4043 |
| net_avg_win | 60.7076 |
| net_avg_loss | -91.4863 |
| avg_hold_time_bars | 21.7289 |
| exposure | 0.5963 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
