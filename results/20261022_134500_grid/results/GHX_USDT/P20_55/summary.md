# EMA Hourly Continuation — GHX/USDT P20_55

**Symbol:** GHX/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 523 |
| net_profit_factor | 0.2861 |
| net_win_rate | 0.3499 |
| gross_profit_factor | 0.5623 |
| gross_win_rate | 0.3690 |
| sharpe_ratio | -11.1923 |
| sortino_ratio | -4.9231 |
| max_drawdown | 0.9675 |
| cagr | -0.9168 |
| net_avg_win | 21.1692 |
| net_avg_loss | -39.8295 |
| avg_hold_time_bars | 5.7476 |
| exposure | 0.2505 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
