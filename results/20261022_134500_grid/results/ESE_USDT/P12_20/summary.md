# EMA Hourly Continuation — ESE/USDT P12_20

**Symbol:** ESE/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1290 |
| net_profit_factor | 0.3210 |
| net_win_rate | 0.3682 |
| gross_profit_factor | 0.7833 |
| gross_win_rate | 0.4000 |
| sharpe_ratio | -13.7209 |
| sortino_ratio | -7.0340 |
| max_drawdown | 0.9999 |
| cagr | -0.9770 |
| net_avg_win | 9.9505 |
| net_avg_loss | -18.0684 |
| avg_hold_time_bars | 3.5225 |
| exposure | 0.2065 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
