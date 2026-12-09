# EMA Hourly Continuation — SD/USDT P12_144

**Symbol:** SD/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 350 |
| net_profit_factor | 0.4896 |
| net_win_rate | 0.4114 |
| gross_profit_factor | 0.6972 |
| gross_win_rate | 0.4200 |
| sharpe_ratio | -5.3312 |
| sortino_ratio | -1.8901 |
| max_drawdown | 0.7277 |
| cagr | -0.5887 |
| net_avg_win | 47.0729 |
| net_avg_loss | -67.2134 |
| avg_hold_time_bars | 20.8429 |
| exposure | 0.6030 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
