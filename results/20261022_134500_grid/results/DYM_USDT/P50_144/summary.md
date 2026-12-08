# EMA Hourly Continuation — DYM/USDT P50_144

**Symbol:** DYM/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 249 |
| net_profit_factor | 0.7394 |
| net_win_rate | 0.4980 |
| gross_profit_factor | 1.0486 |
| gross_win_rate | 0.5060 |
| sharpe_ratio | -2.2374 |
| sortino_ratio | -0.6804 |
| max_drawdown | 0.4335 |
| cagr | -0.2734 |
| net_avg_win | 81.0783 |
| net_avg_loss | -108.7796 |
| avg_hold_time_bars | 13.9960 |
| exposure | 0.2904 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
