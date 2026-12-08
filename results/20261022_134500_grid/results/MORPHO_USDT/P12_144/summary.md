# EMA Hourly Continuation — MORPHO/USDT P12_144

**Symbol:** MORPHO/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 266 |
| net_profit_factor | 0.5741 |
| net_win_rate | 0.4586 |
| gross_profit_factor | 0.8605 |
| gross_win_rate | 0.4737 |
| sharpe_ratio | -3.4663 |
| sortino_ratio | -1.0687 |
| max_drawdown | 0.5309 |
| cagr | -0.4039 |
| net_avg_win | 56.0926 |
| net_avg_loss | -82.7802 |
| avg_hold_time_bars | 30.4586 |
| exposure | 0.6752 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
