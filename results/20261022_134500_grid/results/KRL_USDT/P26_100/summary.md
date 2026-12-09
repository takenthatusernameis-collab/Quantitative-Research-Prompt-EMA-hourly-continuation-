# EMA Hourly Continuation — KRL/USDT P26_100

**Symbol:** KRL/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 182 |
| net_profit_factor | 0.2655 |
| net_win_rate | 0.3791 |
| gross_profit_factor | 0.8854 |
| gross_win_rate | 0.4725 |
| sharpe_ratio | -6.7912 |
| sortino_ratio | -1.7849 |
| max_drawdown | 0.7275 |
| cagr | -0.6105 |
| net_avg_win | 37.9891 |
| net_avg_loss | -87.3718 |
| avg_hold_time_bars | 24.6429 |
| exposure | 0.3738 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
