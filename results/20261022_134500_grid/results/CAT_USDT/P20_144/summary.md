# EMA Hourly Continuation — CAT/USDT P20_144

**Symbol:** CAT/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 315 |
| net_profit_factor | 0.5679 |
| net_win_rate | 0.4413 |
| gross_profit_factor | 0.7745 |
| gross_win_rate | 0.4413 |
| sharpe_ratio | -4.1005 |
| sortino_ratio | -1.3915 |
| max_drawdown | 0.5989 |
| cagr | -0.4796 |
| net_avg_win | 55.8983 |
| net_avg_loss | -77.7400 |
| avg_hold_time_bars | 20.1079 |
| exposure | 0.5278 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
