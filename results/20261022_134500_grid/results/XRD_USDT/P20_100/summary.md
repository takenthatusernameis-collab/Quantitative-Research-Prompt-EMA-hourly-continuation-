# EMA Hourly Continuation — XRD/USDT P20_100

**Symbol:** XRD/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 361 |
| net_profit_factor | 0.3785 |
| net_win_rate | 0.3906 |
| gross_profit_factor | 0.5790 |
| gross_win_rate | 0.3906 |
| sharpe_ratio | -6.4416 |
| sortino_ratio | -2.3039 |
| max_drawdown | 0.7954 |
| cagr | -0.6797 |
| net_avg_win | 34.1115 |
| net_avg_loss | -57.7614 |
| avg_hold_time_bars | 16.0277 |
| exposure | 0.4822 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
