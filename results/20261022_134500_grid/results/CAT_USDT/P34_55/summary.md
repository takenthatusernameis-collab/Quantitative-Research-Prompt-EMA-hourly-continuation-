# EMA Hourly Continuation — CAT/USDT P34_55

**Symbol:** CAT/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 516 |
| net_profit_factor | 0.3771 |
| net_win_rate | 0.3876 |
| gross_profit_factor | 0.7610 |
| gross_win_rate | 0.4089 |
| sharpe_ratio | -10.0783 |
| sortino_ratio | -4.4177 |
| max_drawdown | 0.9514 |
| cagr | -0.8900 |
| net_avg_win | 28.7975 |
| net_avg_loss | -48.3324 |
| avg_hold_time_bars | 3.1628 |
| exposure | 0.1360 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
