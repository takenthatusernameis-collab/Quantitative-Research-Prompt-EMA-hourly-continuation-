# EMA Hourly Continuation — PORTAL/USDT P34_144

**Symbol:** PORTAL/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 350 |
| net_profit_factor | 0.6500 |
| net_win_rate | 0.4657 |
| gross_profit_factor | 0.9057 |
| gross_win_rate | 0.4686 |
| sharpe_ratio | -3.6531 |
| sortino_ratio | -1.3012 |
| max_drawdown | 0.5892 |
| cagr | -0.4620 |
| net_avg_win | 65.2091 |
| net_avg_loss | -87.4396 |
| avg_hold_time_bars | 13.6829 |
| exposure | 0.3991 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
