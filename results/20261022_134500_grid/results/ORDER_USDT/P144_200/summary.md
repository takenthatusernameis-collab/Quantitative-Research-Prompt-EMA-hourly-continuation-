# EMA Hourly Continuation — ORDER/USDT P144_200

**Symbol:** ORDER/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 209 |
| net_profit_factor | 0.6321 |
| net_win_rate | 0.5167 |
| gross_profit_factor | 1.0831 |
| gross_win_rate | 0.5263 |
| sharpe_ratio | -2.5533 |
| sortino_ratio | -0.7173 |
| max_drawdown | 0.3948 |
| cagr | -0.2810 |
| net_avg_win | 57.8570 |
| net_avg_loss | -97.8692 |
| avg_hold_time_bars | 4.6268 |
| exposure | 0.0806 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
