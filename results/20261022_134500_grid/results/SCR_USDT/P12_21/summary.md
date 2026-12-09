# EMA Hourly Continuation — SCR/USDT P12_21

**Symbol:** SCR/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 737 |
| net_profit_factor | 0.3516 |
| net_win_rate | 0.4233 |
| gross_profit_factor | 0.8111 |
| gross_win_rate | 0.4518 |
| sharpe_ratio | -11.3163 |
| sortino_ratio | -5.8850 |
| max_drawdown | 0.9836 |
| cagr | -0.9492 |
| net_avg_win | 17.0880 |
| net_avg_loss | -35.6772 |
| avg_hold_time_bars | 2.6079 |
| exposure | 0.1602 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
