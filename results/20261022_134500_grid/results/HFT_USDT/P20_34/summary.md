# EMA Hourly Continuation — HFT/USDT P20_34

**Symbol:** HFT/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 714 |
| net_profit_factor | 0.3214 |
| net_win_rate | 0.3655 |
| gross_profit_factor | 0.6595 |
| gross_win_rate | 0.3852 |
| sharpe_ratio | -12.2246 |
| sortino_ratio | -6.2784 |
| max_drawdown | 0.9857 |
| cagr | -0.9534 |
| net_avg_win | 17.8822 |
| net_avg_loss | -32.0585 |
| avg_hold_time_bars | 2.7577 |
| exposure | 0.1627 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
