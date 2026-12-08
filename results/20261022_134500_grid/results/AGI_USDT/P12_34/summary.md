# EMA Hourly Continuation — AGI/USDT P12_34

**Symbol:** AGI/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 522 |
| net_profit_factor | 0.4618 |
| net_win_rate | 0.4483 |
| gross_profit_factor | 0.9579 |
| gross_win_rate | 0.4732 |
| sharpe_ratio | -6.8716 |
| sortino_ratio | -2.9719 |
| max_drawdown | 0.8700 |
| cagr | -0.7703 |
| net_avg_win | 31.7753 |
| net_avg_loss | -55.9098 |
| avg_hold_time_bars | 7.5670 |
| exposure | 0.3292 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
