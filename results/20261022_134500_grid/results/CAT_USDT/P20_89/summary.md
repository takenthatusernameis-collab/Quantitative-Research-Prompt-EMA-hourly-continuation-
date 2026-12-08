# EMA Hourly Continuation — CAT/USDT P20_89

**Symbol:** CAT/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 462 |
| net_profit_factor | 0.4757 |
| net_win_rate | 0.4156 |
| gross_profit_factor | 0.7458 |
| gross_win_rate | 0.4242 |
| sharpe_ratio | -6.8723 |
| sortino_ratio | -2.8185 |
| max_drawdown | 0.8489 |
| cagr | -0.7421 |
| net_avg_win | 39.8781 |
| net_avg_loss | -59.6077 |
| avg_hold_time_bars | 9.3896 |
| exposure | 0.3615 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
