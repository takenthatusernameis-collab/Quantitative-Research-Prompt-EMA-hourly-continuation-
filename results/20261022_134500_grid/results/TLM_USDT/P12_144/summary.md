# EMA Hourly Continuation — TLM/USDT P12_144

**Symbol:** TLM/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 393 |
| net_profit_factor | 0.5337 |
| net_win_rate | 0.4402 |
| gross_profit_factor | 0.7952 |
| gross_win_rate | 0.4453 |
| sharpe_ratio | -4.9948 |
| sortino_ratio | -1.8740 |
| max_drawdown | 0.7209 |
| cagr | -0.5896 |
| net_avg_win | 46.8163 |
| net_avg_loss | -68.9830 |
| avg_hold_time_bars | 17.3868 |
| exposure | 0.5648 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
