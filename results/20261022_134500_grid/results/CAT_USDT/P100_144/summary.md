# EMA Hourly Continuation — CAT/USDT P100_144

**Symbol:** CAT/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 307 |
| net_profit_factor | 0.4704 |
| net_win_rate | 0.4463 |
| gross_profit_factor | 0.8785 |
| gross_win_rate | 0.4528 |
| sharpe_ratio | -5.7158 |
| sortino_ratio | -1.9231 |
| max_drawdown | 0.7257 |
| cagr | -0.6082 |
| net_avg_win | 46.8741 |
| net_avg_loss | -80.2998 |
| avg_hold_time_bars | 4.5081 |
| exposure | 0.1153 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
