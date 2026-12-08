# EMA Hourly Continuation — CAT/USDT P12_55

**Symbol:** CAT/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 558 |
| net_profit_factor | 0.4690 |
| net_win_rate | 0.4158 |
| gross_profit_factor | 0.7574 |
| gross_win_rate | 0.4247 |
| sharpe_ratio | -7.9074 |
| sortino_ratio | -3.5653 |
| max_drawdown | 0.9101 |
| cagr | -0.8227 |
| net_avg_win | 34.5050 |
| net_avg_loss | -52.3607 |
| avg_hold_time_bars | 8.2975 |
| exposure | 0.3858 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
