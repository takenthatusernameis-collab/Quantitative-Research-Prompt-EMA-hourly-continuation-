# EMA Hourly Continuation — F/USDT P21_200

**Symbol:** F/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 250 |
| net_profit_factor | 0.6186 |
| net_win_rate | 0.4640 |
| gross_profit_factor | 0.9016 |
| gross_win_rate | 0.4720 |
| sharpe_ratio | -3.2270 |
| sortino_ratio | -0.9766 |
| max_drawdown | 0.4723 |
| cagr | -0.3670 |
| net_avg_win | 65.0834 |
| net_avg_loss | -91.0780 |
| avg_hold_time_bars | 29.3280 |
| exposure | 0.6110 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
