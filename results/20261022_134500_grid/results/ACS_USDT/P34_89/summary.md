# EMA Hourly Continuation — ACS/USDT P34_89

**Symbol:** ACS/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 505 |
| net_profit_factor | 0.2597 |
| net_win_rate | 0.3267 |
| gross_profit_factor | 0.4802 |
| gross_win_rate | 0.3485 |
| sharpe_ratio | -11.3502 |
| sortino_ratio | -4.8864 |
| max_drawdown | 0.9653 |
| cagr | -0.9119 |
| net_avg_win | 20.5199 |
| net_avg_loss | -38.3427 |
| avg_hold_time_bars | 8.0594 |
| exposure | 0.3364 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
