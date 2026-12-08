# EMA Hourly Continuation — SPX/USDT P8_89

**Symbol:** SPX/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 446 |
| net_profit_factor | 0.6345 |
| net_win_rate | 0.4484 |
| gross_profit_factor | 0.8665 |
| gross_win_rate | 0.4552 |
| sharpe_ratio | -4.5286 |
| sortino_ratio | -1.8167 |
| max_drawdown | 0.7047 |
| cagr | -0.5785 |
| net_avg_win | 60.4829 |
| net_avg_loss | -77.4948 |
| avg_hold_time_bars | 16.4686 |
| exposure | 0.6071 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
