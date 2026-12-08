# EMA Hourly Continuation — COOKIE/USDT P34_144

**Symbol:** COOKIE/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 273 |
| net_profit_factor | 0.5472 |
| net_win_rate | 0.4249 |
| gross_profit_factor | 0.7943 |
| gross_win_rate | 0.4322 |
| sharpe_ratio | -4.4674 |
| sortino_ratio | -1.4091 |
| max_drawdown | 0.6066 |
| cagr | -0.4865 |
| net_avg_win | 62.3611 |
| net_avg_loss | -84.2085 |
| avg_hold_time_bars | 16.7912 |
| exposure | 0.3820 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
