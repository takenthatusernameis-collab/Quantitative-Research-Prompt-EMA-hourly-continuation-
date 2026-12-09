# EMA Hourly Continuation — HFT/USDT P26_89

**Symbol:** HFT/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 466 |
| net_profit_factor | 0.5457 |
| net_win_rate | 0.4442 |
| gross_profit_factor | 0.8760 |
| gross_win_rate | 0.4506 |
| sharpe_ratio | -5.5735 |
| sortino_ratio | -2.2573 |
| max_drawdown | 0.7912 |
| cagr | -0.6683 |
| net_avg_win | 45.3879 |
| net_avg_loss | -66.4751 |
| avg_hold_time_bars | 8.4528 |
| exposure | 0.3256 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
