# EMA Hourly Continuation — BAN/USDT P55_89

**Symbol:** BAN/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 419 |
| net_profit_factor | 0.3291 |
| net_win_rate | 0.3938 |
| gross_profit_factor | 0.6453 |
| gross_win_rate | 0.4200 |
| sharpe_ratio | -8.8669 |
| sortino_ratio | -3.4493 |
| max_drawdown | 0.9098 |
| cagr | -0.8252 |
| net_avg_win | 27.0031 |
| net_avg_loss | -53.3012 |
| avg_hold_time_bars | 5.0788 |
| exposure | 0.1773 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
