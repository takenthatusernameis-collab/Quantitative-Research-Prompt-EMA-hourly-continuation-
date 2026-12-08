# EMA Hourly Continuation — DYM/USDT P89_100

**Symbol:** DYM/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 289 |
| net_profit_factor | 0.3866 |
| net_win_rate | 0.4464 |
| gross_profit_factor | 0.9896 |
| gross_win_rate | 0.4740 |
| sharpe_ratio | -7.0808 |
| sortino_ratio | -2.3323 |
| max_drawdown | 0.8124 |
| cagr | -0.7002 |
| net_avg_win | 39.4686 |
| net_avg_loss | -82.3173 |
| avg_hold_time_bars | 3.1592 |
| exposure | 0.0761 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
