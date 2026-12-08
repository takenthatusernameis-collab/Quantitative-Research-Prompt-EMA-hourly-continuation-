# EMA Hourly Continuation — ELA/USDT P89_144

**Symbol:** ELA/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 337 |
| net_profit_factor | 0.3880 |
| net_win_rate | 0.4006 |
| gross_profit_factor | 0.7367 |
| gross_win_rate | 0.4154 |
| sharpe_ratio | -6.9260 |
| sortino_ratio | -2.4278 |
| max_drawdown | 0.8087 |
| cagr | -0.6990 |
| net_avg_win | 37.8898 |
| net_avg_loss | -65.2669 |
| avg_hold_time_bars | 7.2849 |
| exposure | 0.2046 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
