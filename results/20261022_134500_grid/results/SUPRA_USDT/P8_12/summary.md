# EMA Hourly Continuation — SUPRA/USDT P8_12

**Symbol:** SUPRA/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1111 |
| net_profit_factor | 0.3162 |
| net_win_rate | 0.3087 |
| gross_profit_factor | 0.7632 |
| gross_win_rate | 0.3258 |
| sharpe_ratio | -20.1688 |
| sortino_ratio | -13.0640 |
| max_drawdown | 0.9999 |
| cagr | -0.9990 |
| net_avg_win | 13.4776 |
| net_avg_loss | -19.0391 |
| avg_hold_time_bars | 1.9793 |
| exposure | 0.1832 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
