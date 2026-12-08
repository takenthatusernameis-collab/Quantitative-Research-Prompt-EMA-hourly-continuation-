# EMA Hourly Continuation — DMTR/USDT P89_144

**Symbol:** DMTR/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 225 |
| net_profit_factor | 0.5457 |
| net_win_rate | 0.4889 |
| gross_profit_factor | 0.9537 |
| gross_win_rate | 0.4978 |
| sharpe_ratio | -3.5259 |
| sortino_ratio | -1.0167 |
| max_drawdown | 0.5275 |
| cagr | -0.3853 |
| net_avg_win | 53.1300 |
| net_avg_loss | -93.1276 |
| avg_hold_time_bars | 6.0178 |
| exposure | 0.1128 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
