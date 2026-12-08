# EMA Hourly Continuation — HSK/USDT P21_26

**Symbol:** HSK/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 514 |
| net_profit_factor | 0.2157 |
| net_win_rate | 0.3035 |
| gross_profit_factor | 0.7629 |
| gross_win_rate | 0.3988 |
| sharpe_ratio | -15.3315 |
| sortino_ratio | -7.1079 |
| max_drawdown | 0.9963 |
| cagr | -0.9823 |
| net_avg_win | 17.5665 |
| net_avg_loss | -35.4810 |
| avg_hold_time_bars | 4.2899 |
| exposure | 0.1823 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
