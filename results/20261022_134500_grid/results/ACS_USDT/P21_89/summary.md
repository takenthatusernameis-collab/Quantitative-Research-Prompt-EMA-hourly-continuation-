# EMA Hourly Continuation — ACS/USDT P21_89

**Symbol:** ACS/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 530 |
| net_profit_factor | 0.2940 |
| net_win_rate | 0.3377 |
| gross_profit_factor | 0.4924 |
| gross_win_rate | 0.3472 |
| sharpe_ratio | -10.7272 |
| sortino_ratio | -4.6896 |
| max_drawdown | 0.9601 |
| cagr | -0.9018 |
| net_avg_win | 22.3232 |
| net_avg_loss | -38.7184 |
| avg_hold_time_bars | 9.5075 |
| exposure | 0.4165 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
