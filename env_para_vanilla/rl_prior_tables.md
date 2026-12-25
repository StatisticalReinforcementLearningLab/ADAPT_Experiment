# Prior Mean and Variance Summary

`prior_variance` is the diagonal entry of the prior covariance. For `q_td_modify_joint`, the full covariance remains in `rl_priors.json`; this table reports marginal variances.

## PF Priors

| prior_family | model | block | index | feature | prior_mean | prior_variance |
| --- | --- | --- | --- | --- | --- | --- |
| PF | fourSC | theta | 0 | intercept | -0.146222 | 0.122866 |
| PF | fourSC | theta | 1 | stepCountNext4HourLag1 | 0.018849 | 0.027111 |
| PF | fourSC | theta | 2 | yesterdayStepCount | 0.750143 | 0.060243 |
| PF | fourSC | theta | 3 | prior2HourStepCount | 0.177681 | 0.043696 |
| PF | fourSC | theta | 4 | activitySuggestionsSentLast7Days | 0.006793 | 0.034106 |
| PF | fourSC | theta | 5 | activitySuggestionInteractLast7Days | 0.091672 | 0.066065 |
| PF | fourSC | theta | 6 | activeDaysLast7Days | -0.018605 | 0.097686 |
| PF | fourSC | theta | 7 | isWeekend | 0.016452 | 0.061211 |
| PF | fourSC | theta | 8 | decisionTimeSlot | -0.094351 | 0.139603 |
| PF | fourSC | theta | 9 | perceivedUtilityLastWeek | 0.024061 | 0.091663 |
| PF | fourSC | theta | 10 | caeAverageLastWeek | -0.019087 | 0.035809 |
| PF | fourSC | theta | 11 | Ah | -0.008591 | 0.057941 |
| PF | fourSC | theta | 12 | Ah*yesterdayStepCount | 0.130189 | 0.072091 |
| PF | fourSC | theta | 13 | Ah*prior2HourStepCount | -0.013571 | 0.038199 |
| PF | fourSC | theta | 14 | Ah*perceivedUtilityLastWeek | -0.055881 | 0.054808 |
| PF | fourSC | theta | 15 | Ah*caeAverageLastWeek | 0.034979 | 0.045706 |
| PF | fourSC | theta | 16 | Ah*decisionTimeSlot | 0.019232 | 0.026590 |
| PF | antic | theta | 0 | intercept | 0.325462 | 0.011247 |
| PF | antic | theta | 1 | anticipated_affect_yesterday | 0.277285 | 0.007717 |
| PF | antic | theta | 2 | active_status_fraction_7days | -0.051134 | 0.007720 |
| PF | antic | theta | 3 | is_weekend | -0.027707 | 0.004459 |
| PF | antic | theta | 4 | perceived_utility_lastweek | 0.058055 | 0.007276 |
| PF | antic | theta | 5 | CAE_avg_lastweek | 0.241939 | 0.008801 |
| PF | antic | theta | 6 | recent_burden | 0.008960 | 0.003999 |
| PF | antic | theta | 7 | A0_morning | 0.019636 | 0.002659 |
| PF | antic | theta | 8 | A1_afternoon | 0.053544 | 0.001584 |
| PF | antic | theta | 9 | A0_morning_by_perceived_utility_lastweek | -0.013448 | 0.003520 |
| PF | antic | theta | 10 | A1_afternoon_by_perceived_utility_lastweek | -0.029304 | 0.002264 |
| PF | antic | theta | 11 | A0_morning_by_CAE_avg_lastweek | -0.003283 | 0.004957 |
| PF | antic | theta | 12 | A1_afternoon_by_CAE_avg_lastweek | -0.006866 | 0.004722 |
| PF | CAE | theta | 0 | intercept | -0.096003 | 0.093875 |
| PF | CAE | theta | 1 | CAE_avg_lastweek | 0.872151 | 0.057099 |
| PF | CAE | theta | 2 | fourSC_ewma | -0.045210 | 0.017361 |
| PF | CAE | theta | 3 | anticipated_affect_ewma | 0.220531 | 0.017803 |
| PF | CAE_short | theta | 0 | intercept | -0.000115 | 0.066345 |
| PF | CAE_short | theta | 1 | caeAverage | 0.974078 | 0.062139 |

## RL Priors

| prior_family | model | block | index | feature | prior_mean | prior_variance |
| --- | --- | --- | --- | --- | --- | --- |
| RL | reward_shaping | eta | 0 | intercept | 0.005675 | 0.004092 |
| RL | reward_shaping | eta | 1 | weekday_vs_weekend | 0.000946 | 0.000114 |
| RL | reward_shaping | eta | 2 | slot_pm | 0.002837 | 0.001023 |
| RL | reward_shaping | eta | 3 | E_w | 0.050839 | 0.001223 |
| RL | reward_shaping | eta | 4 | b_hat | 0.062540 | 0.003688 |
| RL | reward_shaping | eta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | reward_shaping | eta | 6 | M_Y_anticipated_affect_ewma | 0.076160 | 0.003720 |
| RL | reward_shaping | eta | 7 | M_Y_fourSC_ewma | 0.003375 | 0.003429 |
| RL | reward_shaping | eta | 8 | M_E_pageview_ewma | 0.002394 | 0.001257 |
| RL | reward_shaping | eta | 9 | M_E_fitbit_wear_ewma | -0.017088 | 0.003981 |
| RL | reward_shaping | eta | 10 | M_E_survey_complete_ewma | 0.025511 | 0.003962 |
| RL | reward_shaping | eta | 11 | yesterday_step_count | -0.000291 | 0.005771 |
| RL | reward_shaping | eta | 12 | prior2hour_step_count | -0.029000 | 0.006575 |
| RL | reward_shaping | eta | 13 | active_status_fraction_7days | -0.002925 | 0.006173 |
| RL | reward_shaping | eta | 14 | recent_burden | 0.000147 | 0.000815 |
| RL | reward_shaping | eta | 15 | walk_interaction_7d | -0.016012 | 0.006651 |
| RL | redistribution_stage1_AA | eta | 0 | intercept | 0.183098 | 0.008329 |
| RL | redistribution_stage1_AA | eta | 1 | E_w | 0.003940 | 0.002194 |
| RL | redistribution_stage1_AA | eta | 2 | b_hat | 0.094431 | 0.002598 |
| RL | redistribution_stage1_AA | eta | 3 | b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_AA | eta | 4 | M_Y_anticipated_affect_ewma | 0.226686 | 0.002719 |
| RL | redistribution_stage1_AA | eta | 5 | M_Y_fourSC_ewma | -0.010479 | 0.002255 |
| RL | redistribution_stage1_AA | eta | 6 | M_E_pageview_ewma | 0.019377 | 0.000375 |
| RL | redistribution_stage1_AA | eta | 7 | M_E_fitbit_wear_ewma | -0.007526 | 0.001236 |
| RL | redistribution_stage1_AA | eta | 8 | M_E_survey_complete_ewma | -0.033415 | 0.001246 |
| RL | redistribution_stage1_AA | eta | 9 | yesterday_step_count | 0.013826 | 0.000965 |
| RL | redistribution_stage1_AA | eta | 10 | prior2hour_step_count | 0.007400 | 0.000570 |
| RL | redistribution_stage1_AA | eta | 11 | active_status_fraction_7days | 0.009553 | 0.003395 |
| RL | redistribution_stage1_AA | eta | 12 | recent_burden | 0.000158 | 0.000163 |
| RL | redistribution_stage1_AA | eta | 13 | walk_interaction_7d | 0.006879 | 0.001776 |
| RL | redistribution_stage1_AA | eta | 14 | A | 0.000375 | 0.000860 |
| RL | redistribution_stage1_AA | eta | 15 | A*E_w | -9.412257e-05 | 0.001249 |
| RL | redistribution_stage1_AA | eta | 16 | A*b_hat | -0.000144 | 0.001804 |
| RL | redistribution_stage1_AA | eta | 17 | A*b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_AA | eta | 18 | A*yesterday_step_count | -0.005001 | 0.002163 |
| RL | redistribution_stage1_AA | eta | 19 | A*prior2hour_step_count | 0.008977 | 0.000595 |
| RL | redistribution_stage1_AA | eta | 20 | A*active_status_fraction_7days | 0.001859 | 0.000909 |
| RL | redistribution_stage1_AA | eta | 21 | A*recent_burden | 0.005654 | 0.000334 |
| RL | redistribution_stage1_AA | eta | 22 | A*walk_interaction_7d | -0.010371 | 0.000927 |
| RL | redistribution_stage1_AA | eta | 23 | A*slot_pm | 0.005495 | 0.001391 |
| RL | redistribution_stage1_FW | eta | 0 | intercept | 0.251472 | 0.030733 |
| RL | redistribution_stage1_FW | eta | 1 | E_w | 0.032373 | 0.012699 |
| RL | redistribution_stage1_FW | eta | 2 | b_hat | 0.010002 | 0.013771 |
| RL | redistribution_stage1_FW | eta | 3 | b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_FW | eta | 4 | M_Y_anticipated_affect_ewma | -0.052348 | 0.015848 |
| RL | redistribution_stage1_FW | eta | 5 | M_Y_fourSC_ewma | -0.049427 | 0.015692 |
| RL | redistribution_stage1_FW | eta | 6 | M_E_pageview_ewma | 0.041167 | 0.001327 |
| RL | redistribution_stage1_FW | eta | 7 | M_E_fitbit_wear_ewma | 0.235705 | 0.016541 |
| RL | redistribution_stage1_FW | eta | 8 | M_E_survey_complete_ewma | -0.029585 | 0.011096 |
| RL | redistribution_stage1_FW | eta | 9 | yesterday_step_count | 0.048626 | 0.006781 |
| RL | redistribution_stage1_FW | eta | 10 | prior2hour_step_count | -0.005513 | 0.007246 |
| RL | redistribution_stage1_FW | eta | 11 | active_status_fraction_7days | 0.034287 | 0.018656 |
| RL | redistribution_stage1_FW | eta | 12 | recent_burden | -0.003576 | 0.003221 |
| RL | redistribution_stage1_FW | eta | 13 | walk_interaction_7d | 0.042752 | 0.023361 |
| RL | redistribution_stage1_FW | eta | 14 | A | 0.065463 | 0.010154 |
| RL | redistribution_stage1_FW | eta | 15 | A*E_w | -0.015495 | 0.009957 |
| RL | redistribution_stage1_FW | eta | 16 | A*b_hat | -0.004755 | 0.012077 |
| RL | redistribution_stage1_FW | eta | 17 | A*b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_FW | eta | 18 | A*yesterday_step_count | -0.008035 | 0.018681 |
| RL | redistribution_stage1_FW | eta | 19 | A*prior2hour_step_count | -0.001257 | 0.012642 |
| RL | redistribution_stage1_FW | eta | 20 | A*active_status_fraction_7days | -0.043494 | 0.009924 |
| RL | redistribution_stage1_FW | eta | 21 | A*recent_burden | 0.009442 | 0.005524 |
| RL | redistribution_stage1_FW | eta | 22 | A*walk_interaction_7d | -0.046096 | 0.020427 |
| RL | redistribution_stage1_FW | eta | 23 | A*slot_pm | 0.002554 | 0.018527 |
| RL | redistribution_stage1_PJ | eta | 0 | intercept | 0.091774 | 0.024555 |
| RL | redistribution_stage1_PJ | eta | 1 | E_w | -0.010532 | 0.013332 |
| RL | redistribution_stage1_PJ | eta | 2 | b_hat | 0.032246 | 0.015347 |
| RL | redistribution_stage1_PJ | eta | 3 | b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_PJ | eta | 4 | M_Y_anticipated_affect_ewma | -0.101512 | 0.025545 |
| RL | redistribution_stage1_PJ | eta | 5 | M_Y_fourSC_ewma | -0.013320 | 0.021719 |
| RL | redistribution_stage1_PJ | eta | 6 | M_E_pageview_ewma | 0.012203 | 0.001871 |
| RL | redistribution_stage1_PJ | eta | 7 | M_E_fitbit_wear_ewma | 0.037209 | 0.013894 |
| RL | redistribution_stage1_PJ | eta | 8 | M_E_survey_complete_ewma | 0.147031 | 0.013530 |
| RL | redistribution_stage1_PJ | eta | 9 | yesterday_step_count | 0.018565 | 0.021239 |
| RL | redistribution_stage1_PJ | eta | 10 | prior2hour_step_count | 0.027053 | 0.004424 |
| RL | redistribution_stage1_PJ | eta | 11 | active_status_fraction_7days | 0.048751 | 0.019041 |
| RL | redistribution_stage1_PJ | eta | 12 | recent_burden | 0.017785 | 0.003700 |
| RL | redistribution_stage1_PJ | eta | 13 | walk_interaction_7d | 0.200000 | 0.030298 |
| RL | redistribution_stage1_PJ | eta | 14 | A | -0.015122 | 0.015991 |
| RL | redistribution_stage1_PJ | eta | 15 | A*E_w | 0.011109 | 0.015008 |
| RL | redistribution_stage1_PJ | eta | 16 | A*b_hat | 0.000399 | 0.021236 |
| RL | redistribution_stage1_PJ | eta | 17 | A*b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_PJ | eta | 18 | A*yesterday_step_count | 0.003429 | 0.027522 |
| RL | redistribution_stage1_PJ | eta | 19 | A*prior2hour_step_count | -0.006355 | 0.010785 |
| RL | redistribution_stage1_PJ | eta | 20 | A*active_status_fraction_7days | 0.011790 | 0.016996 |
| RL | redistribution_stage1_PJ | eta | 21 | A*recent_burden | -0.012589 | 0.010195 |
| RL | redistribution_stage1_PJ | eta | 22 | A*walk_interaction_7d | -0.027228 | 0.021487 |
| RL | redistribution_stage1_PJ | eta | 23 | A*slot_pm | -0.005298 | 0.019462 |
| RL | redistribution_stage1_SC | eta | 0 | intercept | 0.002487 | 0.160909 |
| RL | redistribution_stage1_SC | eta | 1 | weekday_vs_weekend | -0.006854 | 0.025210 |
| RL | redistribution_stage1_SC | eta | 2 | slot_pm | -0.079004 | 0.083763 |
| RL | redistribution_stage1_SC | eta | 3 | E_w | -0.085592 | 0.063468 |
| RL | redistribution_stage1_SC | eta | 4 | b_hat | 0.025498 | 0.036921 |
| RL | redistribution_stage1_SC | eta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_SC | eta | 6 | yesterday_step_count | 0.522286 | 0.029440 |
| RL | redistribution_stage1_SC | eta | 7 | prior2hour_step_count | 0.289456 | 0.027143 |
| RL | redistribution_stage1_SC | eta | 8 | active_status_fraction_7days | -0.030742 | 0.089387 |
| RL | redistribution_stage1_SC | eta | 9 | recent_burden | -0.011047 | 0.002157 |
| RL | redistribution_stage1_SC | eta | 10 | walk_interaction_7d | 0.249056 | 0.048081 |
| RL | redistribution_stage1_SC | eta | 11 | A | -0.078441 | 0.016970 |
| RL | redistribution_stage1_SC | eta | 12 | A*slot_pm | 0.044761 | 0.021851 |
| RL | redistribution_stage1_PV | eta | 0 | intercept | -2.938277 | 0.499237 |
| RL | redistribution_stage1_PV | eta | 1 | weekday_vs_weekend | -0.083975 | 0.146544 |
| RL | redistribution_stage1_PV | eta | 2 | slot_pm | -0.100290 | 0.215290 |
| RL | redistribution_stage1_PV | eta | 3 | E_w | 0.021239 | 0.237104 |
| RL | redistribution_stage1_PV | eta | 4 | b_hat | 0.022920 | 0.415538 |
| RL | redistribution_stage1_PV | eta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_PV | eta | 6 | yesterday_step_count | 0.048443 | 0.194037 |
| RL | redistribution_stage1_PV | eta | 7 | prior2hour_step_count | 0.089080 | 0.052894 |
| RL | redistribution_stage1_PV | eta | 8 | active_status_fraction_7days | 0.120826 | 0.399422 |
| RL | redistribution_stage1_PV | eta | 9 | recent_burden | -0.034809 | 0.030911 |
| RL | redistribution_stage1_PV | eta | 10 | walk_interaction_7d | 1.120823 | 0.352069 |
| RL | redistribution_stage1_PV | eta | 11 | A | 0.495811 | 0.376815 |
| RL | redistribution_stage1_PV | eta | 12 | A*slot_pm | 0.073361 | 0.111532 |
| RL | redistribution_stage2_v4 | eta | 0 | redistribution_stage2_v4_coef_0 | -0.048576 | 0.001795 |
| RL | redistribution_stage2_v4 | eta | 1 | redistribution_stage2_v4_coef_1 | -0.008096 | 4.987483e-05 |
| RL | redistribution_stage2_v4 | eta | 2 | redistribution_stage2_v4_coef_2 | -0.026663 | 0.001765 |
| RL | redistribution_stage2_v4 | eta | 3 | redistribution_stage2_v4_coef_3 | 0.055528 | 0.002134 |
| RL | redistribution_stage2_v4 | eta | 4 | redistribution_stage2_v4_coef_4 | 0.000000 | 1.000000 |
| RL | redistribution_stage2_v4 | eta | 5 | redistribution_stage2_v4_coef_5 | 0.107776 | 0.002266 |
| RL | redistribution_stage2_v4 | eta | 6 | redistribution_stage2_v4_coef_6 | 0.014220 | 0.003308 |
| RL | redistribution_stage2_v4 | eta | 7 | redistribution_stage2_v4_coef_7 | 0.004027 | 0.003438 |
| RL | redistribution_stage2_v4 | eta | 8 | redistribution_stage2_v4_coef_8 | -0.063804 | 0.002244 |
| RL | redistribution_stage2_v4 | eta | 9 | redistribution_stage2_v4_coef_9 | 0.013648 | 0.003406 |
| RL | redistribution_stage2_v4 | eta | 10 | redistribution_stage2_v4_coef_10 | -0.068267 | 0.003077 |
| RL | redistribution_stage2_v4 | eta | 11 | redistribution_stage2_v4_coef_11 | -0.063070 | 0.004583 |
| RL | redistribution_stage2_v4 | eta | 12 | redistribution_stage2_v4_coef_12 | -0.007546 | 0.004582 |
| RL | redistribution_stage2_v4 | eta | 13 | redistribution_stage2_v4_coef_13 | 0.000662 | 0.001415 |
| RL | redistribution_stage2_v4 | eta | 14 | redistribution_stage2_v4_coef_14 | -0.069190 | 0.003263 |
| RL | redistribution_stage2_v4 | eta | 15 | redistribution_stage2_v4_coef_15 | -0.011446 | 0.003712 |
| RL | redistribution_stage2_v4 | eta | 16 | redistribution_stage2_v4_coef_16 | -0.010487 | 0.000239 |
| RL | redistribution_stage2_v4 | eta | 17 | redistribution_stage2_v4_coef_17 | 0.170615 | 0.001743 |
| RL | redistribution_stage2_v4 | eta | 18 | redistribution_stage2_v4_coef_18 | 0.132121 | 0.001416 |
| RL | redistribution_stage2_v4 | eta | 19 | redistribution_stage2_v4_coef_19 | 0.110400 | 0.000773 |
| RL | redistribution_stage2_v4_cae | eta | 0 | redistribution_stage2_v4_cae_coef_0 | -0.030697 | 0.001093 |
| RL | redistribution_stage2_v4_cae | eta | 1 | redistribution_stage2_v4_cae_coef_1 | -0.005116 | 3.036323e-05 |
| RL | redistribution_stage2_v4_cae | eta | 2 | redistribution_stage2_v4_cae_coef_2 | 0.004525 | 0.000903 |
| RL | redistribution_stage2_v4_cae | eta | 3 | redistribution_stage2_v4_cae_coef_3 | 0.054346 | 0.001103 |
| RL | redistribution_stage2_v4_cae | eta | 4 | redistribution_stage2_v4_cae_coef_4 | 0.000000 | 1.000000 |
| RL | redistribution_stage2_v4_cae | eta | 5 | redistribution_stage2_v4_cae_coef_5 | 0.095077 | 0.001912 |
| RL | redistribution_stage2_v4_cae | eta | 6 | redistribution_stage2_v4_cae_coef_6 | 0.009787 | 0.001691 |
| RL | redistribution_stage2_v4_cae | eta | 7 | redistribution_stage2_v4_cae_coef_7 | -0.001991 | 0.001782 |
| RL | redistribution_stage2_v4_cae | eta | 8 | redistribution_stage2_v4_cae_coef_8 | -0.040685 | 0.001161 |
| RL | redistribution_stage2_v4_cae | eta | 9 | redistribution_stage2_v4_cae_coef_9 | -0.010962 | 0.001599 |
| RL | redistribution_stage2_v4_cae | eta | 10 | redistribution_stage2_v4_cae_coef_10 | -0.049265 | 0.001722 |
| RL | redistribution_stage2_v4_cae | eta | 11 | redistribution_stage2_v4_cae_coef_11 | -0.049995 | 0.002368 |
| RL | redistribution_stage2_v4_cae | eta | 12 | redistribution_stage2_v4_cae_coef_12 | -0.006419 | 0.002677 |
| RL | redistribution_stage2_v4_cae | eta | 13 | redistribution_stage2_v4_cae_coef_13 | -0.002558 | 0.000621 |
| RL | redistribution_stage2_v4_cae | eta | 14 | redistribution_stage2_v4_cae_coef_14 | -0.068491 | 0.002080 |
| RL | redistribution_stage2_v4_cae | eta | 15 | redistribution_stage2_v4_cae_coef_15 | 0.001082 | 0.001771 |
| RL | redistribution_stage2_v4_cae | eta | 16 | redistribution_stage2_v4_cae_coef_16 | -0.028219 | 0.000141 |
| RL | redistribution_stage2_v4_cae | eta | 17 | redistribution_stage2_v4_cae_coef_17 | 0.075638 | 0.001091 |
| RL | redistribution_stage2_v4_cae | eta | 18 | redistribution_stage2_v4_cae_coef_18 | 0.184510 | 0.000656 |
| RL | redistribution_stage2_v4_cae | eta | 19 | redistribution_stage2_v4_cae_coef_19 | 0.079068 | 0.000461 |
| RL | q_no_td_modify | beta | 0 | intercept | 0.069873 | 0.097049 |
| RL | q_no_td_modify | beta | 1 | weekday_vs_weekend | -0.057951 | 0.066124 |
| RL | q_no_td_modify | beta | 2 | slot_pm | 0.001019 | 0.002101 |
| RL | q_no_td_modify | beta | 3 | E_w | 0.028919 | 0.036622 |
| RL | q_no_td_modify | beta | 4 | b_hat | 1.146740 | 0.062041 |
| RL | q_no_td_modify | beta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | q_no_td_modify | beta | 6 | M_Y_anticipated_affect_ewma | 0.260145 | 0.008036 |
| RL | q_no_td_modify | beta | 7 | M_Y_fourSC_ewma | -0.024125 | 0.005414 |
| RL | q_no_td_modify | beta | 8 | M_E_pageview_ewma | 0.002340 | 0.000276 |
| RL | q_no_td_modify | beta | 9 | M_E_fitbit_wear_ewma | -0.108499 | 0.004645 |
| RL | q_no_td_modify | beta | 10 | M_E_survey_complete_ewma | -0.024956 | 0.008156 |
| RL | q_no_td_modify | beta | 11 | yesterday_step_count | -0.032580 | 0.003064 |
| RL | q_no_td_modify | beta | 12 | prior2hour_step_count | -0.012420 | 0.000734 |
| RL | q_no_td_modify | beta | 13 | active_status_fraction_7days | 0.020330 | 0.036954 |
| RL | q_no_td_modify | beta | 14 | recent_burden | -0.016411 | 0.003814 |
| RL | q_no_td_modify | beta | 15 | walk_interaction_7d | -0.071047 | 0.017337 |
| RL | q_no_td_modify | beta | 16 | A | 0.007786 | 0.001600 |
| RL | q_no_td_modify | beta | 17 | A*E_w | -0.006422 | 0.002602 |
| RL | q_no_td_modify | beta | 18 | A*b_hat | 0.008601 | 0.001072 |
| RL | q_no_td_modify | beta | 19 | A*b_tilde | 0.000000 | 1.000000 |
| RL | q_no_td_modify | beta | 20 | A*yesterday_step_count | 0.000523 | 0.002164 |
| RL | q_no_td_modify | beta | 21 | A*prior2hour_step_count | 0.003915 | 0.000668 |
| RL | q_no_td_modify | beta | 22 | A*active_status_fraction_7days | 0.005564 | 0.001817 |
| RL | q_no_td_modify | beta | 23 | A*recent_burden | -0.005103 | 0.001059 |
| RL | q_no_td_modify | beta | 24 | A*walk_interaction_7d | -0.006726 | 0.001170 |
| RL | q_no_td_modify | beta | 25 | A*weekday_vs_weekend | 0.012767 | 0.005508 |
| RL | q_no_td_modify | beta | 26 | A*slot_pm | -0.009408 | 0.002405 |
| RL | q_no_td_modify_g09 | beta | 0 | intercept | 0.100258 | 0.165483 |
| RL | q_no_td_modify_g09 | beta | 1 | weekday_vs_weekend | -0.056924 | 0.200012 |
| RL | q_no_td_modify_g09 | beta | 2 | slot_pm | 0.004420 | 0.007230 |
| RL | q_no_td_modify_g09 | beta | 3 | E_w | 0.043794 | 0.073120 |
| RL | q_no_td_modify_g09 | beta | 4 | b_hat | 1.537602 | 0.097873 |
| RL | q_no_td_modify_g09 | beta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | q_no_td_modify_g09 | beta | 6 | M_Y_anticipated_affect_ewma | 0.441320 | 0.018862 |
| RL | q_no_td_modify_g09 | beta | 7 | M_Y_fourSC_ewma | -0.030296 | 0.009766 |
| RL | q_no_td_modify_g09 | beta | 8 | M_E_pageview_ewma | 0.004590 | 0.000553 |
| RL | q_no_td_modify_g09 | beta | 9 | M_E_fitbit_wear_ewma | -0.181928 | 0.009794 |
| RL | q_no_td_modify_g09 | beta | 10 | M_E_survey_complete_ewma | -0.035926 | 0.018966 |
| RL | q_no_td_modify_g09 | beta | 11 | yesterday_step_count | -0.041508 | 0.005765 |
| RL | q_no_td_modify_g09 | beta | 12 | prior2hour_step_count | -0.017436 | 0.001607 |
| RL | q_no_td_modify_g09 | beta | 13 | active_status_fraction_7days | 0.021994 | 0.064184 |
| RL | q_no_td_modify_g09 | beta | 14 | recent_burden | -0.020490 | 0.008335 |
| RL | q_no_td_modify_g09 | beta | 15 | walk_interaction_7d | -0.095009 | 0.033556 |
| RL | q_no_td_modify_g09 | beta | 16 | A | 0.016343 | 0.003152 |
| RL | q_no_td_modify_g09 | beta | 17 | A*E_w | -0.010014 | 0.005500 |
| RL | q_no_td_modify_g09 | beta | 18 | A*b_hat | 0.014897 | 0.002285 |
| RL | q_no_td_modify_g09 | beta | 19 | A*b_tilde | 0.000000 | 1.000000 |
| RL | q_no_td_modify_g09 | beta | 20 | A*yesterday_step_count | 0.000424 | 0.004474 |
| RL | q_no_td_modify_g09 | beta | 21 | A*prior2hour_step_count | 0.005850 | 0.001043 |
| RL | q_no_td_modify_g09 | beta | 22 | A*active_status_fraction_7days | -7.955073e-05 | 0.004035 |
| RL | q_no_td_modify_g09 | beta | 23 | A*recent_burden | -0.007672 | 0.001929 |
| RL | q_no_td_modify_g09 | beta | 24 | A*walk_interaction_7d | -0.008419 | 0.002508 |
| RL | q_no_td_modify_g09 | beta | 25 | A*weekday_vs_weekend | 0.013458 | 0.011138 |
| RL | q_no_td_modify_g09 | beta | 26 | A*slot_pm | -0.011316 | 0.004788 |
| RL | q_redistribution_v4 | beta | 0 | intercept | 0.483966 | 0.357683 |
| RL | q_redistribution_v4 | beta | 1 | weekday_vs_weekend | 0.019963 | 0.020888 |
| RL | q_redistribution_v4 | beta | 2 | slot_pm | 0.016300 | 0.004076 |
| RL | q_redistribution_v4 | beta | 3 | E_w | -0.526366 | 0.172811 |
| RL | q_redistribution_v4 | beta | 4 | b_hat | 1.745464 | 0.149413 |
| RL | q_redistribution_v4 | beta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | q_redistribution_v4 | beta | 6 | M_Y_anticipated_affect_ewma | 0.210542 | 0.017998 |
| RL | q_redistribution_v4 | beta | 7 | M_Y_fourSC_ewma | -0.025918 | 0.013696 |
| RL | q_redistribution_v4 | beta | 8 | M_E_pageview_ewma | 0.011163 | 0.006960 |
| RL | q_redistribution_v4 | beta | 9 | M_E_fitbit_wear_ewma | -0.080214 | 0.020659 |
| RL | q_redistribution_v4 | beta | 10 | M_E_survey_complete_ewma | 0.045060 | 0.020149 |
| RL | q_redistribution_v4 | beta | 11 | yesterday_step_count | -0.054941 | 0.024909 |
| RL | q_redistribution_v4 | beta | 12 | prior2hour_step_count | -0.018991 | 0.004724 |
| RL | q_redistribution_v4 | beta | 13 | active_status_fraction_7days | -0.029171 | 0.110103 |
| RL | q_redistribution_v4 | beta | 14 | recent_burden | -0.031821 | 0.052765 |
| RL | q_redistribution_v4 | beta | 15 | walk_interaction_7d | 0.014288 | 0.059798 |
| RL | q_redistribution_v4 | beta | 16 | A | -0.008172 | 0.010525 |
| RL | q_redistribution_v4 | beta | 17 | A*E_w | 0.003806 | 0.008804 |
| RL | q_redistribution_v4 | beta | 18 | A*b_hat | -0.006366 | 0.002614 |
| RL | q_redistribution_v4 | beta | 19 | A*b_tilde | 0.000000 | 1.000000 |
| RL | q_redistribution_v4 | beta | 20 | A*yesterday_step_count | 5.795921e-05 | 0.002327 |
| RL | q_redistribution_v4 | beta | 21 | A*prior2hour_step_count | 0.009220 | 0.001377 |
| RL | q_redistribution_v4 | beta | 22 | A*active_status_fraction_7days | 0.013362 | 0.004487 |
| RL | q_redistribution_v4 | beta | 23 | A*recent_burden | -0.003631 | 0.002513 |
| RL | q_redistribution_v4 | beta | 24 | A*walk_interaction_7d | -0.037601 | 0.003359 |
| RL | q_redistribution_v4 | beta | 25 | A*weekday_vs_weekend | 0.012982 | 0.008704 |
| RL | q_redistribution_v4 | beta | 26 | A*slot_pm | -0.006798 | 0.017288 |
| RL | q_redistribution_v4_cae | beta | 0 | intercept | 0.191412 | 0.258678 |
| RL | q_redistribution_v4_cae | beta | 1 | weekday_vs_weekend | -0.034291 | 0.019882 |
| RL | q_redistribution_v4_cae | beta | 2 | slot_pm | 0.006853 | 0.002961 |
| RL | q_redistribution_v4_cae | beta | 3 | E_w | 0.011239 | 0.101427 |
| RL | q_redistribution_v4_cae | beta | 4 | b_hat | 1.636215 | 0.125646 |
| RL | q_redistribution_v4_cae | beta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | q_redistribution_v4_cae | beta | 6 | M_Y_anticipated_affect_ewma | 0.201105 | 0.013584 |
| RL | q_redistribution_v4_cae | beta | 7 | M_Y_fourSC_ewma | -0.019524 | 0.008121 |
| RL | q_redistribution_v4_cae | beta | 8 | M_E_pageview_ewma | 0.004769 | 0.003770 |
| RL | q_redistribution_v4_cae | beta | 9 | M_E_fitbit_wear_ewma | -0.118699 | 0.012425 |
| RL | q_redistribution_v4_cae | beta | 10 | M_E_survey_complete_ewma | 0.027895 | 0.007428 |
| RL | q_redistribution_v4_cae | beta | 11 | yesterday_step_count | -0.059258 | 0.012068 |
| RL | q_redistribution_v4_cae | beta | 12 | prior2hour_step_count | -0.017671 | 0.002667 |
| RL | q_redistribution_v4_cae | beta | 13 | active_status_fraction_7days | -0.013602 | 0.071848 |
| RL | q_redistribution_v4_cae | beta | 14 | recent_burden | -0.047945 | 0.030004 |
| RL | q_redistribution_v4_cae | beta | 15 | walk_interaction_7d | -0.100432 | 0.042022 |
| RL | q_redistribution_v4_cae | beta | 16 | A | -0.008946 | 0.006838 |
| RL | q_redistribution_v4_cae | beta | 17 | A*E_w | 0.003729 | 0.004094 |
| RL | q_redistribution_v4_cae | beta | 18 | A*b_hat | -0.000778 | 0.002013 |
| RL | q_redistribution_v4_cae | beta | 19 | A*b_tilde | 0.000000 | 1.000000 |
| RL | q_redistribution_v4_cae | beta | 20 | A*yesterday_step_count | 0.001369 | 0.002139 |
| RL | q_redistribution_v4_cae | beta | 21 | A*prior2hour_step_count | 0.008416 | 0.000709 |
| RL | q_redistribution_v4_cae | beta | 22 | A*active_status_fraction_7days | 0.011407 | 0.002463 |
| RL | q_redistribution_v4_cae | beta | 23 | A*recent_burden | -0.002232 | 0.001796 |
| RL | q_redistribution_v4_cae | beta | 24 | A*walk_interaction_7d | -0.014979 | 0.002055 |
| RL | q_redistribution_v4_cae | beta | 25 | A*weekday_vs_weekend | 0.015275 | 0.005540 |
| RL | q_redistribution_v4_cae | beta | 26 | A*slot_pm | -0.021355 | 0.012667 |
| RL | q_redistribution_v4_cae_g0 | beta | 0 | intercept | 0.146537 | 0.062650 |
| RL | q_redistribution_v4_cae_g0 | beta | 1 | weekday_vs_weekend | -0.056805 | 0.271342 |
| RL | q_redistribution_v4_cae_g0 | beta | 2 | slot_pm | -0.002106 | 0.007024 |
| RL | q_redistribution_v4_cae_g0 | beta | 3 | E_w | -0.010013 | 0.040220 |
| RL | q_redistribution_v4_cae_g0 | beta | 4 | b_hat | 0.852559 | 0.042405 |
| RL | q_redistribution_v4_cae_g0 | beta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | q_redistribution_v4_cae_g0 | beta | 6 | M_Y_anticipated_affect_ewma | -0.121769 | 0.020584 |
| RL | q_redistribution_v4_cae_g0 | beta | 7 | M_Y_fourSC_ewma | -0.003313 | 0.010115 |
| RL | q_redistribution_v4_cae_g0 | beta | 8 | M_E_pageview_ewma | 0.000755 | 0.004135 |
| RL | q_redistribution_v4_cae_g0 | beta | 9 | M_E_fitbit_wear_ewma | 0.005451 | 0.015639 |
| RL | q_redistribution_v4_cae_g0 | beta | 10 | M_E_survey_complete_ewma | 0.050028 | 0.019886 |
| RL | q_redistribution_v4_cae_g0 | beta | 11 | yesterday_step_count | -0.031854 | 0.010726 |
| RL | q_redistribution_v4_cae_g0 | beta | 12 | prior2hour_step_count | -0.007267 | 0.002389 |
| RL | q_redistribution_v4_cae_g0 | beta | 13 | active_status_fraction_7days | -0.016278 | 0.019498 |
| RL | q_redistribution_v4_cae_g0 | beta | 14 | recent_burden | -0.034604 | 0.018114 |
| RL | q_redistribution_v4_cae_g0 | beta | 15 | walk_interaction_7d | -0.059791 | 0.024570 |
| RL | q_redistribution_v4_cae_g0 | beta | 16 | A | -0.025037 | 0.003690 |
| RL | q_redistribution_v4_cae_g0 | beta | 17 | A*E_w | 0.010491 | 0.007384 |
| RL | q_redistribution_v4_cae_g0 | beta | 18 | A*b_hat | -0.012819 | 0.003826 |
| RL | q_redistribution_v4_cae_g0 | beta | 19 | A*b_tilde | 0.000000 | 1.000000 |
| RL | q_redistribution_v4_cae_g0 | beta | 20 | A*yesterday_step_count | 0.002149 | 0.004559 |
| RL | q_redistribution_v4_cae_g0 | beta | 21 | A*prior2hour_step_count | 0.005226 | 0.001514 |
| RL | q_redistribution_v4_cae_g0 | beta | 22 | A*active_status_fraction_7days | 0.019459 | 0.005577 |
| RL | q_redistribution_v4_cae_g0 | beta | 23 | A*recent_burden | 0.002830 | 0.002178 |
| RL | q_redistribution_v4_cae_g0 | beta | 24 | A*walk_interaction_7d | -0.011587 | 0.004691 |
| RL | q_redistribution_v4_cae_g0 | beta | 25 | A*weekday_vs_weekend | 0.019632 | 0.012130 |
| RL | q_redistribution_v4_cae_g0 | beta | 26 | A*slot_pm | -0.012391 | 0.013134 |

## Joint Modified-TD Priors

| prior_family | model | block | index | feature | prior_mean | prior_variance |
| --- | --- | --- | --- | --- | --- | --- |
| Joint Modified TD | q_td_modify_joint | eta | 0 | eta_intercept | 0.681909 | 0.151564 |
| Joint Modified TD | q_td_modify_joint | eta | 1 | eta_E_w | -0.102012 | 0.096223 |
| Joint Modified TD | q_td_modify_joint | eta | 2 | eta_b_hat | -0.332990 | 0.087966 |
| Joint Modified TD | q_td_modify_joint | eta | 3 | eta_b_tilde | 0.000000 | 1.000000 |
| Joint Modified TD | q_td_modify_joint | beta | 4 | beta_intercept | 0.563750 | 0.104710 |
| Joint Modified TD | q_td_modify_joint | beta | 5 | beta_weekday_vs_weekend | -0.091567 | 0.160720 |
| Joint Modified TD | q_td_modify_joint | beta | 6 | beta_slot_pm | 0.114990 | 0.004352 |
| Joint Modified TD | q_td_modify_joint | beta | 7 | beta_E_w | -0.057847 | 0.062045 |
| Joint Modified TD | q_td_modify_joint | beta | 8 | beta_b_hat | 0.089126 | 0.065225 |
| Joint Modified TD | q_td_modify_joint | beta | 9 | beta_b_tilde | 0.000000 | 1.000000 |
| Joint Modified TD | q_td_modify_joint | beta | 10 | beta_M_Y_anticipated_affect_ewma | 0.715972 | 0.018712 |
| Joint Modified TD | q_td_modify_joint | beta | 11 | beta_M_Y_fourSC_ewma | -0.026624 | 0.007621 |
| Joint Modified TD | q_td_modify_joint | beta | 12 | beta_M_E_pageview_ewma | 0.009128 | 0.001115 |
| Joint Modified TD | q_td_modify_joint | beta | 13 | beta_M_E_fitbit_wear_ewma | -0.313873 | 0.007828 |
| Joint Modified TD | q_td_modify_joint | beta | 14 | beta_M_E_survey_complete_ewma | -0.057451 | 0.014974 |
| Joint Modified TD | q_td_modify_joint | beta | 15 | beta_yesterday_step_count | -0.005976 | 0.003471 |
| Joint Modified TD | q_td_modify_joint | beta | 16 | beta_prior2hour_step_count | -0.009720 | 0.001357 |
| Joint Modified TD | q_td_modify_joint | beta | 17 | beta_active_status_fraction_7days | 0.020909 | 0.037888 |
| Joint Modified TD | q_td_modify_joint | beta | 18 | beta_recent_burden | -0.006897 | 0.001993 |
| Joint Modified TD | q_td_modify_joint | beta | 19 | beta_walk_interaction_7d | -0.009482 | 0.012595 |
| Joint Modified TD | q_td_modify_joint | beta | 20 | beta_A | 0.033170 | 0.001983 |
| Joint Modified TD | q_td_modify_joint | beta | 21 | beta_A*E_w | -0.011992 | 0.003261 |
| Joint Modified TD | q_td_modify_joint | beta | 22 | beta_A*b_hat | -0.056852 | 0.002473 |
| Joint Modified TD | q_td_modify_joint | beta | 23 | beta_A*b_tilde | 0.000000 | 1.000000 |
| Joint Modified TD | q_td_modify_joint | beta | 24 | beta_A*yesterday_step_count | 0.001070 | 0.002454 |
| Joint Modified TD | q_td_modify_joint | beta | 25 | beta_A*prior2hour_step_count | 0.002115 | 0.000929 |
| Joint Modified TD | q_td_modify_joint | beta | 26 | beta_A*active_status_fraction_7days | -0.008902 | 0.002148 |
| Joint Modified TD | q_td_modify_joint | beta | 27 | beta_A*recent_burden | -0.002393 | 0.001451 |
| Joint Modified TD | q_td_modify_joint | beta | 28 | beta_A*walk_interaction_7d | 0.005623 | 0.003257 |
| Joint Modified TD | q_td_modify_joint | beta | 29 | beta_A*weekday_vs_weekend | -0.000954 | 0.009067 |
| Joint Modified TD | q_td_modify_joint | beta | 30 | beta_A*slot_pm | -0.020817 | 0.003139 |

## Pooled PF Regression Coefficients

Coefficients are from the all-user stacked ridge fits used as PF prior means. `p_value` uses ridge sandwich standard errors and is approximate because ridge shrinks coefficients. `identified=False` marks zero-variance design columns; SE / p-values are omitted for those rows.

| model | outcome | index | feature | coefficient | identified | feature_std | std_error | t_stat | p_value | significant_0.05 | significant_0.01 | n_obs | n_features | ridge_alpha | residual_sigma2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| fourSC | 4hour_step_norm | 0 | intercept | -0.146222 | False | 0.000000 |  |  |  | False | False | 3997 | 17 | 1.000000 | 0.485236 |
| fourSC | 4hour_step_norm | 1 | stepCountNext4HourLag1 | 0.018849 | True | 0.883720 | 0.018990 | 0.992610 | 0.320961 | False | False | 3997 | 17 | 1.000000 | 0.485236 |
| fourSC | 4hour_step_norm | 2 | yesterdayStepCount | 0.750143 | True | 0.753771 | 0.030249 | 24.798728 | 2.298563e-126 | True | True | 3997 | 17 | 1.000000 | 0.485236 |
| fourSC | 4hour_step_norm | 3 | prior2HourStepCount | 0.177681 | True | 0.939204 | 0.018090 | 9.822173 | 1.625910e-22 | True | True | 3997 | 17 | 1.000000 | 0.485236 |
| fourSC | 4hour_step_norm | 4 | activitySuggestionsSentLast7Days | 0.006793 | True | 0.966338 | 0.011775 | 0.576952 | 0.564005 | False | False | 3997 | 17 | 1.000000 | 0.485236 |
| fourSC | 4hour_step_norm | 5 | activitySuggestionInteractLast7Days | 0.091672 | True | 0.352015 | 0.031880 | 2.875531 | 0.004055 | True | True | 3997 | 17 | 1.000000 | 0.485236 |
| fourSC | 4hour_step_norm | 6 | activeDaysLast7Days | -0.018605 | True | 0.274059 | 0.041800 | -0.445099 | 0.656273 | False | False | 3997 | 17 | 1.000000 | 0.485236 |
| fourSC | 4hour_step_norm | 7 | isWeekend | 0.016452 | True | 0.374422 | 0.029481 | 0.558045 | 0.576845 | False | False | 3997 | 17 | 1.000000 | 0.485236 |
| fourSC | 4hour_step_norm | 8 | decisionTimeSlot | -0.094351 | True | 0.496750 | 0.031700 | -2.976346 | 0.002935 | True | True | 3997 | 17 | 1.000000 | 0.485236 |
| fourSC | 4hour_step_norm | 9 | perceivedUtilityLastWeek | 0.024061 | True | 0.598624 | 0.028292 | 0.850471 | 0.395114 | False | False | 3997 | 17 | 1.000000 | 0.485236 |
| fourSC | 4hour_step_norm | 10 | caeAverageLastWeek | -0.019087 | True | 0.867716 | 0.019280 | -0.989974 | 0.322247 | False | False | 3997 | 17 | 1.000000 | 0.485236 |
| fourSC | 4hour_step_norm | 11 | Ah | -0.008591 | True | 0.499992 | 0.057985 | -0.148158 | 0.882226 | False | False | 3997 | 17 | 1.000000 | 0.485236 |
| fourSC | 4hour_step_norm | 12 | Ah*yesterdayStepCount | 0.130189 | True | 0.610376 | 0.032869 | 3.960786 | 7.601030e-05 | True | True | 3997 | 17 | 1.000000 | 0.485236 |
| fourSC | 4hour_step_norm | 13 | Ah*prior2HourStepCount | -0.013571 | True | 0.677505 | 0.024826 | -0.546654 | 0.584647 | False | False | 3997 | 17 | 1.000000 | 0.485236 |
| fourSC | 4hour_step_norm | 14 | Ah*perceivedUtilityLastWeek | -0.055881 | True | 0.752412 | 0.039145 | -1.427532 | 0.153505 | False | False | 3997 | 17 | 1.000000 | 0.485236 |
| fourSC | 4hour_step_norm | 15 | Ah*caeAverageLastWeek | 0.034979 | True | 0.606781 | 0.027057 | 1.292775 | 0.196164 | False | False | 3997 | 17 | 1.000000 | 0.485236 |
| fourSC | 4hour_step_norm | 16 | Ah*decisionTimeSlot | 0.019232 | True | 0.409364 | 0.044818 | 0.429111 | 0.667866 | False | False | 3997 | 17 | 1.000000 | 0.485236 |
| antic | anticipated_affect_norm | 0 | intercept | 0.325462 | False | 0.000000 |  |  |  | False | False | 1089 | 13 | 1.000000 | 0.042943 |
| antic | anticipated_affect_norm | 1 | anticipated_affect_yesterday | 0.277285 | True | 0.359183 | 0.021772 | 12.735968 | 1.040628e-34 | True | True | 1089 | 13 | 1.000000 | 0.042943 |
| antic | anticipated_affect_norm | 2 | active_status_fraction_7days | -0.051134 | True | 0.203766 | 0.030667 | -1.667395 | 0.095727 | False | False | 1089 | 13 | 1.000000 | 0.042943 |
| antic | anticipated_affect_norm | 3 | is_weekend | -0.027707 | True | 0.370612 | 0.017009 | -1.628945 | 0.103617 | False | False | 1089 | 13 | 1.000000 | 0.042943 |
| antic | anticipated_affect_norm | 4 | perceived_utility_lastweek | 0.058055 | True | 0.573315 | 0.020376 | 2.849158 | 0.004467 | True | True | 1089 | 13 | 1.000000 | 0.042943 |
| antic | anticipated_affect_norm | 5 | CAE_avg_lastweek | 0.241939 | True | 0.890422 | 0.014361 | 16.846423 | 1.070881e-56 | True | True | 1089 | 13 | 1.000000 | 0.042943 |
| antic | anticipated_affect_norm | 6 | recent_burden | 0.008960 | True | 0.903986 | 0.007063 | 1.268524 | 0.204885 | False | False | 1089 | 13 | 1.000000 | 0.042943 |
| antic | anticipated_affect_norm | 7 | A0_morning | 0.019636 | True | 0.499770 | 0.030816 | 0.637204 | 0.524128 | False | False | 1089 | 13 | 1.000000 | 0.042943 |
| antic | anticipated_affect_norm | 8 | A1_afternoon | 0.053544 | True | 0.499907 | 0.030655 | 1.746640 | 0.080985 | False | False | 1089 | 13 | 1.000000 | 0.042943 |
| antic | anticipated_affect_norm | 9 | A0_morning_by_perceived_utility_lastweek | -0.013448 | True | 0.735212 | 0.023233 | -0.578825 | 0.562828 | False | False | 1089 | 13 | 1.000000 | 0.042943 |
| antic | anticipated_affect_norm | 10 | A1_afternoon_by_perceived_utility_lastweek | -0.029304 | True | 0.745673 | 0.023166 | -1.264937 | 0.206168 | False | False | 1089 | 13 | 1.000000 | 0.042943 |
| antic | anticipated_affect_norm | 11 | A0_morning_by_CAE_avg_lastweek | -0.003283 | True | 0.653840 | 0.015394 | -0.213280 | 0.831149 | False | False | 1089 | 13 | 1.000000 | 0.042943 |
| antic | anticipated_affect_norm | 12 | A1_afternoon_by_CAE_avg_lastweek | -0.006866 | True | 0.618690 | 0.015306 | -0.448561 | 0.653839 | False | False | 1089 | 13 | 1.000000 | 0.042943 |
| CAE | CAE_avg_norm | 0 | intercept | -0.096003 | False | 0.000000 |  |  |  | False | False | 299 | 4 | 1.000000 | 0.155619 |
| CAE | CAE_avg_norm | 1 | CAE_avg_lastweek | 0.872151 | True | 0.974942 | 0.034494 | 25.284044 | 7.971969e-76 | True | True | 299 | 4 | 1.000000 | 0.155619 |
| CAE | CAE_avg_norm | 2 | fourSC_ewma | -0.045210 | True | 0.577828 | 0.039405 | -1.147333 | 0.252174 | False | False | 299 | 4 | 1.000000 | 0.155619 |
| CAE | CAE_avg_norm | 3 | anticipated_affect_ewma | 0.220531 | True | 0.386848 | 0.085039 | 2.593300 | 0.009980 | True | True | 299 | 4 | 1.000000 | 0.155619 |

## Pooled PF GEE Coefficients

Population-averaged GEE fits on the same stacked PF designs, clustered by `ParticipantIdentifier`. `p_value` uses GEE sandwich standard errors with exchangeable working correlation. `identified=False` marks zero-variance design columns; SE / p-values are omitted for those rows. These are for inference/audit only; PF priors still use ridge.

| coefficient | robust_se | z_stat | p_value | significant_0.05 | significant_0.01 | model | outcome | index | feature | identified | feature_std | n_obs | n_clusters | n_features | working_correlation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| -0.224326 |  |  |  | False | False | fourSC | 4hour_step_norm | 0 | intercept | False | 0.000000 | 3997 | 43 | 17 | exchangeable |
| -0.104250 | 0.029537 | -3.529433 | 0.000416 | True | True | fourSC | 4hour_step_norm | 1 | stepCountNext4HourLag1 | True | 0.883720 | 3997 | 43 | 17 | exchangeable |
| 0.208562 | 0.054848 | 3.802545 | 0.000143 | True | True | fourSC | 4hour_step_norm | 2 | yesterdayStepCount | True | 0.753771 | 3997 | 43 | 17 | exchangeable |
| 0.173045 | 0.027545 | 6.282157 | 3.339077e-10 | True | True | fourSC | 4hour_step_norm | 3 | prior2HourStepCount | True | 0.939204 | 3997 | 43 | 17 | exchangeable |
| 0.009781 | 0.013559 | 0.721327 | 0.470708 | False | False | fourSC | 4hour_step_norm | 4 | activitySuggestionsSentLast7Days | True | 0.966338 | 3997 | 43 | 17 | exchangeable |
| 0.064069 | 0.050605 | 1.266071 | 0.205488 | False | False | fourSC | 4hour_step_norm | 5 | activitySuggestionInteractLast7Days | True | 0.352015 | 3997 | 43 | 17 | exchangeable |
| 0.207509 | 0.117708 | 1.762910 | 0.077916 | False | False | fourSC | 4hour_step_norm | 6 | activeDaysLast7Days | True | 0.274059 | 3997 | 43 | 17 | exchangeable |
| 0.019277 | 0.033844 | 0.569575 | 0.568966 | False | False | fourSC | 4hour_step_norm | 7 | isWeekend | True | 0.374422 | 3997 | 43 | 17 | exchangeable |
| -0.113738 | 0.073756 | -1.542070 | 0.123057 | False | False | fourSC | 4hour_step_norm | 8 | decisionTimeSlot | True | 0.496750 | 3997 | 43 | 17 | exchangeable |
| -0.009322 | 0.037781 | -0.246730 | 0.805117 | False | False | fourSC | 4hour_step_norm | 9 | perceivedUtilityLastWeek | True | 0.598624 | 3997 | 43 | 17 | exchangeable |
| 0.005108 | 0.032293 | 0.158167 | 0.874325 | False | False | fourSC | 4hour_step_norm | 10 | caeAverageLastWeek | True | 0.867716 | 3997 | 43 | 17 | exchangeable |
| 0.008882 | 0.047841 | 0.185659 | 0.852712 | False | False | fourSC | 4hour_step_norm | 11 | Ah | True | 0.499992 | 3997 | 43 | 17 | exchangeable |
| 0.024408 | 0.046457 | 0.525389 | 0.599313 | False | False | fourSC | 4hour_step_norm | 12 | Ah*yesterdayStepCount | True | 0.610376 | 3997 | 43 | 17 | exchangeable |
| -0.016045 | 0.034938 | -0.459249 | 0.646055 | False | False | fourSC | 4hour_step_norm | 13 | Ah*prior2HourStepCount | True | 0.677505 | 3997 | 43 | 17 | exchangeable |
| -0.029585 | 0.025486 | -1.160830 | 0.245711 | False | False | fourSC | 4hour_step_norm | 14 | Ah*perceivedUtilityLastWeek | True | 0.752412 | 3997 | 43 | 17 | exchangeable |
| 0.009375 | 0.027367 | 0.342578 | 0.731916 | False | False | fourSC | 4hour_step_norm | 15 | Ah*caeAverageLastWeek | True | 0.606781 | 3997 | 43 | 17 | exchangeable |
| 0.001697 | 0.049168 | 0.034522 | 0.972461 | False | False | fourSC | 4hour_step_norm | 16 | Ah*decisionTimeSlot | True | 0.409364 | 3997 | 43 | 17 | exchangeable |
| 0.399494 |  |  |  | False | False | antic | anticipated_affect_norm | 0 | intercept | False | 0.000000 | 1089 | 41 | 13 | exchangeable |
| 0.086873 | 0.031045 | 2.798264 | 0.005138 | True | True | antic | anticipated_affect_norm | 1 | anticipated_affect_yesterday | True | 0.359183 | 1089 | 41 | 13 | exchangeable |
| 0.006822 | 0.053317 | 0.127948 | 0.898190 | False | False | antic | anticipated_affect_norm | 2 | active_status_fraction_7days | True | 0.203766 | 1089 | 41 | 13 | exchangeable |
| -0.010162 | 0.017255 | -0.588942 | 0.555900 | False | False | antic | anticipated_affect_norm | 3 | is_weekend | True | 0.370612 | 1089 | 41 | 13 | exchangeable |
| 0.034721 | 0.030487 | 1.138873 | 0.254756 | False | False | antic | anticipated_affect_norm | 4 | perceived_utility_lastweek | True | 0.573315 | 1089 | 41 | 13 | exchangeable |
| 0.169331 | 0.034188 | 4.952959 | 7.309322e-07 | True | True | antic | anticipated_affect_norm | 5 | CAE_avg_lastweek | True | 0.890422 | 1089 | 41 | 13 | exchangeable |
| 0.003348 | 0.005598 | 0.598118 | 0.549761 | False | False | antic | anticipated_affect_norm | 6 | recent_burden | True | 0.903986 | 1089 | 41 | 13 | exchangeable |
| -0.014925 | 0.024708 | -0.604065 | 0.545801 | False | False | antic | anticipated_affect_norm | 7 | A0_morning | True | 0.499770 | 1089 | 41 | 13 | exchangeable |
| 0.023694 | 0.024210 | 0.978684 | 0.327736 | False | False | antic | anticipated_affect_norm | 8 | A1_afternoon | True | 0.499907 | 1089 | 41 | 13 | exchangeable |
| 0.013384 | 0.018720 | 0.714973 | 0.474626 | False | False | antic | anticipated_affect_norm | 9 | A0_morning_by_perceived_utility_lastweek | True | 0.735212 | 1089 | 41 | 13 | exchangeable |
| -0.007115 | 0.017970 | -0.395914 | 0.692168 | False | False | antic | anticipated_affect_norm | 10 | A1_afternoon_by_perceived_utility_lastweek | True | 0.745673 | 1089 | 41 | 13 | exchangeable |
| 0.006751 | 0.010478 | 0.644359 | 0.519343 | False | False | antic | anticipated_affect_norm | 11 | A0_morning_by_CAE_avg_lastweek | True | 0.653840 | 1089 | 41 | 13 | exchangeable |
| -0.012026 | 0.014412 | -0.834434 | 0.404036 | False | False | antic | anticipated_affect_norm | 12 | A1_afternoon_by_CAE_avg_lastweek | True | 0.618690 | 1089 | 41 | 13 | exchangeable |
| -0.070799 |  |  |  | False | False | CAE | CAE_avg_norm | 0 | intercept | False | 0.000000 | 299 | 42 | 4 | exchangeable |
| 0.930287 | 0.033431 | 27.826683 | 2.063204e-170 | True | True | CAE | CAE_avg_norm | 1 | CAE_avg_lastweek | True | 0.974942 | 299 | 42 | 4 | exchangeable |
| -0.034609 | 0.024539 | -1.410350 | 0.158436 | False | False | CAE | CAE_avg_norm | 2 | fourSC_ewma | True | 0.577828 | 299 | 42 | 4 | exchangeable |
| 0.150670 | 0.070762 | 2.129230 | 0.033235 | True | False | CAE | CAE_avg_norm | 3 | anticipated_affect_ewma | True | 0.386848 | 299 | 42 | 4 | exchangeable |

## Pooled RL Q GEE Coefficients

Gaussian GEE on the final fitted-Q regression from pooled FQI (``phi_obs`` vs bootstrap targets), clustered by participant. ``identified=False`` marks structurally unused features with zero design variance (e.g. ``b_tilde``, masked day-6 mediators); SE / p-values are omitted for those rows. RL priors still use ridge-FQI for ``mu_0_micro``; all-zero design columns get ``UNIDENTIFIED_PRIOR_VAR`` instead of the ``MIN_SIGMA2`` floor.

| coefficient | robust_se | z_stat | p_value | significant_0.05 | significant_0.01 | model | outcome | index | feature | identified | feature_std | n_obs | n_clusters | n_features | working_correlation | fqi_iters | ridge_alpha | residual_sigma2 | block |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.070186 |  |  |  | False | False | q_no_td_modify | fqi_target | 0 | intercept | False | 0.000000 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| -0.057597 | 0.027691 | -2.080008 | 0.037525 | True | False | q_no_td_modify | fqi_target | 1 | weekday_vs_weekend | True | 0.372678 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| 0.001339 | 0.011015 | 0.121535 | 0.903268 | False | False | q_no_td_modify | fqi_target | 2 | slot_pm | True | 0.500000 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| 0.027906 | 0.003980 | 7.011337 | 2.360517e-12 | True | True | q_no_td_modify | fqi_target | 3 | E_w | True | 0.601122 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| 1.154516 | 0.004105 | 281.268425 | 0.000000 | True | True | q_no_td_modify | fqi_target | 4 | b_hat | True | 0.927266 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| 9.539341e-17 |  |  |  | False | False | q_no_td_modify | fqi_target | 5 | b_tilde | False | 0.000000 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| 0.257428 | 0.009890 | 26.029861 | 2.274706e-149 | True | True | q_no_td_modify | fqi_target | 6 | M_Y_anticipated_affect_ewma | True | 0.357107 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| -0.025258 | 0.003068 | -8.232630 | 1.831473e-16 | True | True | q_no_td_modify | fqi_target | 7 | M_Y_fourSC_ewma | True | 0.937721 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| 0.001798 | 0.001590 | 1.131027 | 0.258044 | False | False | q_no_td_modify | fqi_target | 8 | M_E_pageview_ewma | True | 1.070627 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| -0.107044 | 0.005885 | -18.188658 | 6.347514e-74 | True | True | q_no_td_modify | fqi_target | 9 | M_E_fitbit_wear_ewma | True | 0.444043 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| -0.026448 | 0.005270 | -5.018516 | 5.207215e-07 | True | True | q_no_td_modify | fqi_target | 10 | M_E_survey_complete_ewma | True | 0.403344 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| -0.031647 | 0.001798 | -17.604463 | 2.276555e-69 | True | True | q_no_td_modify | fqi_target | 11 | yesterday_step_count | True | 1.067725 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| -0.017118 | 0.005203 | -3.289963 | 0.001002 | True | True | q_no_td_modify | fqi_target | 12 | prior2hour_step_count | True | 0.911471 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| 0.022468 | 0.009708 | 2.314361 | 0.020648 | True | False | q_no_td_modify | fqi_target | 13 | active_status_fraction_7days | True | 0.258416 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| -0.016429 | 0.002946 | -5.577162 | 2.444735e-08 | True | True | q_no_td_modify | fqi_target | 14 | recent_burden | True | 0.860425 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| -0.073427 | 0.008044 | -9.128286 | 6.959214e-20 | True | True | q_no_td_modify | fqi_target | 15 | walk_interaction_7d | True | 0.341588 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| 0.007410 | 0.019543 | 0.379187 | 0.704549 | False | False | q_no_td_modify | fqi_target | 16 | A | True | 0.499919 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| -0.006150 | 0.008501 | -0.723388 | 0.469441 | False | False | q_no_td_modify | fqi_target | 17 | A*E_w | True | 0.755734 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| 0.007952 | 0.007154 | 1.111656 | 0.266286 | False | False | q_no_td_modify | fqi_target | 18 | A*b_hat | True | 0.648567 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| -1.277003e-16 |  |  |  | False | False | q_no_td_modify | fqi_target | 19 | A*b_tilde | False | 0.000000 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| 0.002103 | 0.002453 | 0.857046 | 0.391419 | False | False | q_no_td_modify | fqi_target | 20 | A*yesterday_step_count | True | 0.783006 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| 0.003696 | 0.003914 | 0.944235 | 0.345049 | False | False | q_no_td_modify | fqi_target | 21 | A*prior2hour_step_count | True | 0.646943 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| 0.006512 | 0.016247 | 0.400796 | 0.688571 | False | False | q_no_td_modify | fqi_target | 22 | A*active_status_fraction_7days | True | 0.367047 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| -0.005671 | 0.005452 | -1.040333 | 0.298185 | False | False | q_no_td_modify | fqi_target | 23 | A*recent_burden | True | 0.607342 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| -0.005820 | 0.015392 | -0.378082 | 0.705370 | False | False | q_no_td_modify | fqi_target | 24 | A*walk_interaction_7d | True | 0.319545 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| 0.013037 | 0.027996 | 0.465691 | 0.641436 | False | False | q_no_td_modify | fqi_target | 25 | A*weekday_vs_weekend | True | 0.281550 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
| -0.011462 | 0.010153 | -1.129007 | 0.258895 | False | False | q_no_td_modify | fqi_target | 26 | A*slot_pm | True | 0.428683 | 4896 | 42 | 27 | exchangeable | 25 | 1.000000 | 0.029148 | beta |
