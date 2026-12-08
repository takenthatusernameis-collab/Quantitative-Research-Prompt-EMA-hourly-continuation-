# EMA Hourly Continuation — LRC/USDT P20_200

**Symbol:** LRC/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 330 |
| net_profit_factor | 0.5193 |
| net_win_rate | 0.4121 |
| gross_profit_factor | 0.7083 |
| gross_win_rate | 0.4121 |
| sharpe_ratio | -5.0362 |
| sortino_ratio | -1.7501 |
| max_drawdown | 0.6863 |
| cagr | -0.5606 |
| net_avg_win | 53.6783 |
| net_avg_loss | -72.4642 |
| avg_hold_time_bars | 21.5848 |
| exposure | 0.5936 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
