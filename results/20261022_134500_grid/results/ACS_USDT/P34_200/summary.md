# EMA Hourly Continuation — ACS/USDT P34_200

**Symbol:** ACS/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 344 |
| net_profit_factor | 0.2895 |
| net_win_rate | 0.3256 |
| gross_profit_factor | 0.4385 |
| gross_win_rate | 0.3256 |
| sharpe_ratio | -8.5517 |
| sortino_ratio | -2.9853 |
| max_drawdown | 0.8747 |
| cagr | -0.7763 |
| net_avg_win | 31.7772 |
| net_avg_loss | -52.9940 |
| avg_hold_time_bars | 17.3023 |
| exposure | 0.4919 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
