# EMA Hourly Continuation — GHX/USDT P8_89

**Symbol:** GHX/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 512 |
| net_profit_factor | 0.3208 |
| net_win_rate | 0.3633 |
| gross_profit_factor | 0.5415 |
| gross_win_rate | 0.3828 |
| sharpe_ratio | -9.2828 |
| sortino_ratio | -3.9628 |
| max_drawdown | 0.9383 |
| cagr | -0.8661 |
| net_avg_win | 23.7767 |
| net_avg_loss | -42.2879 |
| avg_hold_time_bars | 12.1016 |
| exposure | 0.5163 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
