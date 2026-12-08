# EMA Hourly Continuation — F/USDT P12_21

**Symbol:** F/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 773 |
| net_profit_factor | 0.3318 |
| net_win_rate | 0.4140 |
| gross_profit_factor | 0.7785 |
| gross_win_rate | 0.4554 |
| sharpe_ratio | -12.6140 |
| sortino_ratio | -6.7221 |
| max_drawdown | 0.9922 |
| cagr | -0.9701 |
| net_avg_win | 15.3879 |
| net_avg_loss | -32.7645 |
| avg_hold_time_bars | 2.9806 |
| exposure | 0.1920 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
