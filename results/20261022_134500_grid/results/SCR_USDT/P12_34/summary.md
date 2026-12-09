# EMA Hourly Continuation — SCR/USDT P12_34

**Symbol:** SCR/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 673 |
| net_profit_factor | 0.4638 |
| net_win_rate | 0.4562 |
| gross_profit_factor | 0.8710 |
| gross_win_rate | 0.4681 |
| sharpe_ratio | -8.1826 |
| sortino_ratio | -4.0539 |
| max_drawdown | 0.9381 |
| cagr | -0.8618 |
| net_avg_win | 26.3004 |
| net_avg_loss | -47.5665 |
| avg_hold_time_bars | 4.1189 |
| exposure | 0.2310 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
