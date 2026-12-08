# EMA Hourly Continuation — F/USDT P8_89

**Symbol:** F/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 446 |
| net_profit_factor | 0.5972 |
| net_win_rate | 0.4552 |
| gross_profit_factor | 0.9264 |
| gross_win_rate | 0.4641 |
| sharpe_ratio | -5.3764 |
| sortino_ratio | -2.1769 |
| max_drawdown | 0.7636 |
| cagr | -0.6439 |
| net_avg_win | 55.2751 |
| net_avg_loss | -77.3238 |
| avg_hold_time_bars | 16.8161 |
| exposure | 0.6250 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
