# EMA Hourly Continuation — ELA/USDT P21_55

**Symbol:** ELA/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 592 |
| net_profit_factor | 0.3167 |
| net_win_rate | 0.3682 |
| gross_profit_factor | 0.6020 |
| gross_win_rate | 0.3801 |
| sharpe_ratio | -10.7098 |
| sortino_ratio | -4.9719 |
| max_drawdown | 0.9676 |
| cagr | -0.9172 |
| net_avg_win | 20.5643 |
| net_avg_loss | -37.8434 |
| avg_hold_time_bars | 5.0591 |
| exposure | 0.2496 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
