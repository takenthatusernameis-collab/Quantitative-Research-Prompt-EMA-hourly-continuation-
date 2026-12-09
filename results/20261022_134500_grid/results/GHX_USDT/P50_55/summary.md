# EMA Hourly Continuation — GHX/USDT P50_55

**Symbol:** GHX/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 457 |
| net_profit_factor | 0.1102 |
| net_win_rate | 0.2451 |
| gross_profit_factor | 0.3858 |
| gross_win_rate | 0.3151 |
| sharpe_ratio | -15.3076 |
| sortino_ratio | -6.7025 |
| max_drawdown | 0.9929 |
| cagr | -0.9731 |
| net_avg_win | 10.9769 |
| net_avg_loss | -32.3438 |
| avg_hold_time_bars | 2.7899 |
| exposure | 0.1062 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
