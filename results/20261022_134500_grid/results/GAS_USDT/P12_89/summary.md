# EMA Hourly Continuation — GAS/USDT P12_89

**Symbol:** GAS/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 378 |
| net_profit_factor | 0.4915 |
| net_win_rate | 0.4392 |
| gross_profit_factor | 0.8101 |
| gross_win_rate | 0.4418 |
| sharpe_ratio | -5.9542 |
| sortino_ratio | -2.1939 |
| max_drawdown | 0.7723 |
| cagr | -0.6577 |
| net_avg_win | 44.8166 |
| net_avg_loss | -71.4018 |
| avg_hold_time_bars | 18.1349 |
| exposure | 0.5713 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
