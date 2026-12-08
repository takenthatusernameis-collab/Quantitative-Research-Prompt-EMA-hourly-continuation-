# EMA Hourly Continuation — SPX/USDT P20_21

**Symbol:** SPX/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 708 |
| net_profit_factor | 0.1973 |
| net_win_rate | 0.3065 |
| gross_profit_factor | 0.5156 |
| gross_win_rate | 0.3630 |
| sharpe_ratio | -16.9317 |
| sortino_ratio | -8.9353 |
| max_drawdown | 0.9990 |
| cagr | -0.9933 |
| net_avg_win | 11.3184 |
| net_avg_loss | -25.3484 |
| avg_hold_time_bars | 1.6624 |
| exposure | 0.0973 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
