Last updated: 2026-12-07

# مكتبة taxcalc للغة APL

مكتبة taxcalc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `taxcalc`.

## التثبيت

```
عمار مكتبة تحميل taxcalc
```

أو من داخل مشروعك:

```apl
استورد taxcalc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `taxcalc`، فلازم تكون متسطبة:

```
pip install taxcalc
```

## الكلمات اللي بتضيفها

**149 عنصراً عربياً** (الدوال: 119، الثوابت: 30).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تاكسكالك_باراميتيرس_باراميتيرس` | `taxcalc.parameters.Parameters` | دالة |
| `تاكسكالك_باراميتيرس_باراميتيرس_ادجوست` | `taxcalc.parameters.Parameters.adjust` | دالة |
| `تاكسكالك_باراميتيرس_باراميتيرس_ادجوست_ويث_ينديكسينج` | `taxcalc.parameters.Parameters.adjust_with_indexing` | دالة |
| `تاكسكالك_باراميتيرس_باراميتيرس_جلب_فهرس_معدل` | `taxcalc.parameters.Parameters.get_index_rate` | دالة |
| `تاكسكالك_باراميتيرس_باراميتيرس_ضبط_راتيس` | `taxcalc.parameters.Parameters.set_rates` | دالة |
| `تاكسكالك_باراميتيرس_باراميتيرس_ضبط_سنة` | `taxcalc.parameters.Parameters.set_year` | دالة |
| `تاكسكالك_باراميتيرس_باراميتيرس_مدّد_فونك` | `taxcalc.parameters.Parameters.extend_func` | دالة |
| `تاكسكالك_باراميتيرس_باراميتيرس_ميتاداتا` | `taxcalc.parameters.Parameters.metadata` | دالة |
| `تاكسكالك_باراميتيرس_باراميتيرس_واج_جروث_راتيس` | `taxcalc.parameters.Parameters.wage_growth_rates` | دالة |
| `تاكسكالك_باراميتيرس_باراميتيرس_يرس_ين_ريفيسيون` | `taxcalc.parameters.Parameters.years_in_revision` | دالة |
| `تاكسكالك_باراميتيرس_باراميتيرس_ينفلاتيون_راتيس` | `taxcalc.parameters.Parameters.inflation_rates` | دالة |
| `تاكسكالك_باراميتيرس_باراميتيرس_ينيتياليز` | `taxcalc.parameters.Parameters.initialize` | دالة |
| `تاكسكالك_باراميتيرس_كومباتيبل_بيانات_ستشيما` | `taxcalc.parameters.CompatibleDataSchema` | دالة |
| `تاكسكالك_باراميتيرس_هل_بارامتولس_فورمات` | `taxcalc.parameters.is_paramtools_format` | دالة |
| `تاكسكالك_بوليسي_بوليسي` | `taxcalc.policy.Policy` | دالة |
| `تاكسكالك_بوليسي_بوليسي_اقرأ_جسون_ريفورم` | `taxcalc.policy.Policy.read_json_reform` | دالة |
| `تاكسكالك_بوليسي_بوليسي_باراميتير_قائمة` | `taxcalc.policy.Policy.parameter_list` | دالة |
| `تاكسكالك_بوليسي_بوليسي_رقم_من_يرس` | `taxcalc.policy.Policy.number_of_years` | دالة |
| `تاكسكالك_بوليسي_بوليسي_ضبط_راتيس` | `taxcalc.policy.Policy.set_rates` | دالة |
| `تاكسكالك_بوليسي_بوليسي_يمبليمينت_ريفورم` | `taxcalc.policy.Policy.implement_reform` | دالة |
| `تاكسكالك_بيانات_بيانات` | `taxcalc.data.Data` | دالة |
| `تاكسكالك_بيانات_بيانات_زيرو_اوت_تشانجينج_كالكولاتيد_فارس` | `taxcalc.data.Data.zero_out_changing_calculated_vars` | دالة |
| `تاكسكالك_بيانات_بيانات_ينكريمينت_سنة` | `taxcalc.data.Data.increment_year` | دالة |
| `تاكسكالك_تاكسكالسيو_تاكس_كالك_IO` | `taxcalc.taxcalcio.TaxCalcIO` | دالة |
| `تاكسكالك_تاكسكالسيو_تاكس_كالك_IO_احذف_اوتبوت_فيليس` | `taxcalc.taxcalcio.TaxCalcIO.delete_output_files` | دالة |
| `تاكسكالك_تاكسكالسيو_تاكس_كالك_IO_ادفانك_إلى_سنة` | `taxcalc.taxcalcio.TaxCalcIO.advance_to_year` | دالة |
| `تاكسكالك_تاكسكالسيو_تاكس_كالك_IO_اكتب_بوليسي_بارامس_فيليس` | `taxcalc.taxcalcio.TaxCalcIO.write_policy_params_files` | دالة |
| `تاكسكالك_تاكسكالسيو_تاكس_كالك_IO_اناليز` | `taxcalc.taxcalcio.TaxCalcIO.analyze` | دالة |
| `تاكسكالك_تاكسكالسيو_تاكس_كالك_IO_اوتبوت_فيليباث` | `taxcalc.taxcalcio.TaxCalcIO.output_filepath` | دالة |
| `تاكسكالك_تاكسكالسيو_تاكس_كالك_IO_تاكس_سنة` | `taxcalc.taxcalcio.TaxCalcIO.tax_year` | دالة |
| `تاكسكالك_تاكسكالسيو_تاكس_كالك_IO_فرّغ_فاريابليس` | `taxcalc.taxcalcio.TaxCalcIO.dump_variables` | دالة |
| `تاكسكالك_تاكسكالسيو_تاكس_كالك_IO_ينيت` | `taxcalc.taxcalcio.TaxCalcIO.init` | دالة |
| `تاكسكالك_جروديف_جرو_ديف` | `taxcalc.growdiff.GrowDiff` | دالة |
| `تاكسكالك_جروديف_جرو_ديف_ابلي_إلى` | `taxcalc.growdiff.GrowDiff.apply_to` | دالة |
| `تاكسكالك_جروديف_جرو_ديف_اقرأ_جسون_حدّث` | `taxcalc.growdiff.GrowDiff.read_json_update` | دالة |
| `تاكسكالك_جروديف_جرو_ديف_حدّث_جروديف` | `taxcalc.growdiff.GrowDiff.update_growdiff` | دالة |
| `تاكسكالك_جروديف_جرو_ديف_ضبط_راتيس` | `taxcalc.growdiff.GrowDiff.set_rates` | دالة |
| `تاكسكالك_جروديف_جرو_ديف_يملك_أي_ريسبونس` | `taxcalc.growdiff.GrowDiff.has_any_response` | دالة |
| `تاكسكالك_جروفاكتورس_جرو_فاكتورس` | `taxcalc.growfactors.GrowFactors` | دالة |
| `تاكسكالك_جروفاكتورس_جرو_فاكتورس_بريك_ينفلاتيون_راتيس` | `taxcalc.growfactors.GrowFactors.price_inflation_rates` | دالة |
| `تاكسكالك_جروفاكتورس_جرو_فاكتورس_حدّث` | `taxcalc.growfactors.GrowFactors.update` | دالة |
| `تاكسكالك_جروفاكتورس_جرو_فاكتورس_عامل_قيمة` | `taxcalc.growfactors.GrowFactors.factor_value` | دالة |
| `تاكسكالك_جروفاكتورس_جرو_فاكتورس_واج_جروث_راتيس` | `taxcalc.growfactors.GrowFactors.wage_growth_rates` | دالة |
| `تاكسكالك_ديكوراتورس_إنشاء_ابلي_فونكتيون_نص` | `taxcalc.decorators.create_apply_function_string` | دالة |
| `تاكسكالك_ديكوراتورس_إنشاء_توبليفيل_فونكتيون_نص` | `taxcalc.decorators.create_toplevel_function_string` | دالة |
| `تاكسكالك_ديكوراتورس_ابلي_جيت` | `taxcalc.decorators.apply_jit` | دالة |
| `تاكسكالك_ديكوراتورس_جلب_ريتورن_نود` | `taxcalc.decorators.GetReturnNode` | دالة |
| `تاكسكالك_ديكوراتورس_جلب_ريتورن_نود_فيسيت_ريتورن` | `taxcalc.decorators.GetReturnNode.visit_Return` | دالة |
| `تاكسكالك_ديكوراتورس_كرر_جيت` | `taxcalc.decorators.iterate_jit` | دالة |
| `تاكسكالك_ديكوراتورس_ماك_ابلي_فونكتيون` | `taxcalc.decorators.make_apply_function` | دالة |
| `تاكسكالك_ديكوراتورس_يد_غلاف` | `taxcalc.decorators.id_wrapper` | دالة |
| `تاكسكالك_ريكوردس_ريكوردس` | `taxcalc.records.Records` | دالة |
| `تاكسكالك_ريكوردس_ريكوردس_اقرأ_كبس_بيانات` | `taxcalc.records.Records.read_cps_data` | دالة |
| `تاكسكالك_ريكوردس_ريكوردس_بوف_كونستروكتور` | `taxcalc.records.Records.puf_constructor` | دالة |
| `تاكسكالك_ريكوردس_ريكوردس_تمد_كونستروكتور` | `taxcalc.records.Records.tmd_constructor` | دالة |
| `تاكسكالك_ريكوردس_ريكوردس_كبس_كونستروكتور` | `taxcalc.records.Records.cps_constructor` | دالة |
| `تاكسكالك_ريكوردس_ريكوردس_ينكريمينت_سنة` | `taxcalc.records.Records.increment_year` | دالة |
| `تاكسكالك_كالكفونكتيونس_بينيفيت_بروجرامس` | `taxcalc.calcfunctions.BenefitPrograms` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور` | `taxcalc.calculator.Calculator` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_إجمالي_ويغت` | `taxcalc.calculator.Calculator.total_weight` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_اتر_جراف` | `taxcalc.calculator.Calculator.atr_graph` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_ادفانك_إلى_سنة` | `taxcalc.calculator.Calculator.advance_to_year` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_اري` | `taxcalc.calculator.Calculator.array` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_اقرأ_جسون_بارام_وبجيكتس` | `taxcalc.calculator.Calculator.read_json_param_objects` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_بتش_جراف` | `taxcalc.calculator.Calculator.pch_graph` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_بوليسي_بارام` | `taxcalc.calculator.Calculator.policy_param` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_داتافرام` | `taxcalc.calculator.Calculator.dataframe` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_دياجنوستيك_تابل` | `taxcalc.calculator.Calculator.diagnostic_table` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_ديستريبوتيون_تابليس` | `taxcalc.calculator.Calculator.distribution_tables` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_ريستور_ريكوردس` | `taxcalc.calculator.Calculator.restore_records` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_ريفورم_دوكومينتاتيون` | `taxcalc.calculator.Calculator.reform_documentation` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_زيروري` | `taxcalc.calculator.Calculator.zeroarray` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_ستور_ريكوردس` | `taxcalc.calculator.Calculator.store_records` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_سي_افتيرتاكس_ينكوم` | `taxcalc.calculator.Calculator.ce_aftertax_income` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_فرق_تابل` | `taxcalc.calculator.Calculator.difference_table` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_كالك_كل` | `taxcalc.calculator.Calculator.calc_all` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_كونسومب_بارام` | `taxcalc.calculator.Calculator.consump_param` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_كونسومب_بينفال_بارامس` | `taxcalc.calculator.Calculator.consump_benval_params` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_متر` | `taxcalc.calculator.Calculator.mtr` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_متر_جراف` | `taxcalc.calculator.Calculator.mtr_graph` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_ن_65` | `taxcalc.calculator.Calculator.n65` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_ويغتيد_إجمالي` | `taxcalc.calculator.Calculator.weighted_total` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_ينكاري` | `taxcalc.calculator.Calculator.incarray` | دالة |
| `تاكسكالك_كالكولاتور_كالكولاتور_ينكريمينت_سنة` | `taxcalc.calculator.Calculator.increment_year` | دالة |
| `تاكسكالك_كلي_تك_كلي_تك_مين` | `taxcalc.cli.tc.cli_tc_main` | دالة |
| `تاكسكالك_كونسومبتيون_كونسومبتيون` | `taxcalc.consumption.Consumption` | دالة |
| `تاكسكالك_كونسومبتيون_كونسومبتيون_اقرأ_جسون_حدّث` | `taxcalc.consumption.Consumption.read_json_update` | دالة |
| `تاكسكالك_كونسومبتيون_كونسومبتيون_بينفال_بارامس` | `taxcalc.consumption.Consumption.benval_params` | دالة |
| `تاكسكالك_كونسومبتيون_كونسومبتيون_حدّث_كونسومبتيون` | `taxcalc.consumption.Consumption.update_consumption` | دالة |
| `تاكسكالك_كونسومبتيون_كونسومبتيون_ريسبونس` | `taxcalc.consumption.Consumption.response` | دالة |
| `تاكسكالك_كونسومبتيون_كونسومبتيون_ضبط_راتيس` | `taxcalc.consumption.Consumption.set_rates` | دالة |
| `تاكسكالك_كونسومبتيون_كونسومبتيون_يملك_ريسبونس` | `taxcalc.consumption.Consumption.has_response` | دالة |
| `تاكسكالك_وتيلس_أضف_كوانتيل_تابل_رو_فاريابل` | `taxcalc.utils.add_quantile_table_row_variable` | دالة |
| `تاكسكالك_وتيلس_أضف_ينكوم_تابل_رو_فاريابل` | `taxcalc.utils.add_income_table_row_variable` | دالة |
| `تاكسكالك_وتيلس_إنشاء_دياجنوستيك_تابل` | `taxcalc.utils.create_diagnostic_table` | دالة |
| `تاكسكالك_وتيلس_إنشاء_ديستريبوتيون_تابل` | `taxcalc.utils.create_distribution_table` | دالة |
| `تاكسكالك_وتيلس_إنشاء_فرق_تابل` | `taxcalc.utils.create_difference_table` | دالة |
| `تاكسكالك_وتيلس_اتر_جراف_بيانات` | `taxcalc.utils.atr_graph_data` | دالة |
| `تاكسكالك_وتيلس_احذف_ملف` | `taxcalc.utils.delete_file` | دالة |
| `تاكسكالك_وتيلس_اقرأ_يج_جسون` | `taxcalc.utils.read_egg_json` | دالة |
| `تاكسكالك_وتيلس_اقرأ_يج_كسف` | `taxcalc.utils.read_egg_csv` | دالة |
| `تاكسكالك_وتيلس_اكتب_جراف_ملف` | `taxcalc.utils.write_graph_file` | دالة |
| `تاكسكالك_وتيلس_بتش_جراف_بلوت` | `taxcalc.utils.pch_graph_plot` | دالة |
| `تاكسكالك_وتيلس_بتش_جراف_بيانات` | `taxcalc.utils.pch_graph_data` | دالة |
| `تاكسكالك_وتيلس_بوتستراب_سي_سي` | `taxcalc.utils.bootstrap_se_ci` | دالة |
| `تاكسكالك_وتيلس_جسون_إلى_قاموس` | `taxcalc.utils.json_to_dict` | دالة |
| `تاكسكالك_وتيلس_جلب_سومس` | `taxcalc.utils.get_sums` | دالة |
| `تاكسكالك_وتيلس_سي_افتيرتاكس_يكسبانديد_ينكوم` | `taxcalc.utils.ce_aftertax_expanded_income` | دالة |
| `تاكسكالك_وتيلس_سيرتينتي_يكويفالينت` | `taxcalc.utils.certainty_equivalent` | دالة |
| `تاكسكالك_وتيلس_كستر_جراف_بلوت` | `taxcalc.utils.xtr_graph_plot` | دالة |
| `تاكسكالك_وتيلس_متر_جراف_بيانات` | `taxcalc.utils.mtr_graph_data` | دالة |
| `تاكسكالك_وتيلس_ونويغتيد_مجموع` | `taxcalc.utils.unweighted_sum` | دالة |
| `تاكسكالك_وتيلس_ويغتيد_مجموع` | `taxcalc.utils.weighted_sum` | دالة |
| `تاكسكالك_وتيلس_يسويلاستيك_وتيليتي_فونكتيون` | `taxcalc.utils.isoelastic_utility_function` | دالة |
| `تاكسكالك_وتيلس_يكسبيكتيد_وتيليتي` | `taxcalc.utils.expected_utility` | دالة |
| `تاكسكالك_وتيلسبرفت_اجي_ويغتيد` | `taxcalc.utilsprvt.agi_weighted` | دالة |
| `تاكسكالك_وتيلسبرفت_واج_ويغتيد` | `taxcalc.utilsprvt.wage_weighted` | دالة |
| `تاكسكالك_وتيلسبرفت_ويغتيد_متوسط` | `taxcalc.utilsprvt.weighted_mean` | دالة |
| `تاكسكالك_وتيلسبرفت_يكسبانديد_ينكوم_ويغتيد` | `taxcalc.utilsprvt.expanded_income_weighted` | دالة |
| `تاكسكالك_بوليسي_بوليسي_JSON_START_YEAR` | `taxcalc.policy.Policy.JSON_START_YEAR` | ثابت |
| `تاكسكالك_بوليسي_بوليسي_LAST_KNOWN_YEAR` | `taxcalc.policy.Policy.LAST_KNOWN_YEAR` | ثابت |
| `تاكسكالك_بوليسي_بوليسي_LAST_بودجيت_YEAR` | `taxcalc.policy.Policy.LAST_BUDGET_YEAR` | ثابت |
| `تاكسكالك_بوليسي_بوليسي_ديفاولتس_FILE_NAME` | `taxcalc.policy.Policy.DEFAULTS_FILE_NAME` | ثابت |
| `تاكسكالك_بوليسي_بوليسي_ديفاولتس_FILE_PATH` | `taxcalc.policy.Policy.DEFAULTS_FILE_PATH` | ثابت |
| `تاكسكالك_جروديف_جرو_ديف_JSON_START_YEAR` | `taxcalc.growdiff.GrowDiff.JSON_START_YEAR` | ثابت |
| `تاكسكالك_جروديف_جرو_ديف_ديفاولتس_FILE_NAME` | `taxcalc.growdiff.GrowDiff.DEFAULTS_FILE_NAME` | ثابت |
| `تاكسكالك_جروديف_جرو_ديف_ديفاولتس_FILE_PATH` | `taxcalc.growdiff.GrowDiff.DEFAULTS_FILE_PATH` | ثابت |
| `تاكسكالك_جروفاكتورس_جرو_فاكتورس_FILE_PATH` | `taxcalc.growfactors.GrowFactors.FILE_PATH` | ثابت |
| `تاكسكالك_ديكوراتورس_DO_JIT` | `taxcalc.decorators.DO_JIT` | ثابت |
| `تاكسكالك_ريكوردس_ريكوردس_CODE_PATH` | `taxcalc.records.Records.CODE_PATH` | ثابت |
| `تاكسكالك_ريكوردس_ريكوردس_بوفكسف_YEAR` | `taxcalc.records.Records.PUFCSV_YEAR` | ثابت |
| `تاكسكالك_ريكوردس_ريكوردس_تمدكسف_YEAR` | `taxcalc.records.Records.TMDCSV_YEAR` | ثابت |
| `تاكسكالك_ريكوردس_ريكوردس_فارينفو_FILE_NAME` | `taxcalc.records.Records.VARINFO_FILE_NAME` | ثابت |
| `تاكسكالك_ريكوردس_ريكوردس_فارينفو_FILE_PATH` | `taxcalc.records.Records.VARINFO_FILE_PATH` | ثابت |
| `تاكسكالك_ريكوردس_ريكوردس_كبسكسف_YEAR` | `taxcalc.records.Records.CPSCSV_YEAR` | ثابت |
| `تاكسكالك_كلي_تك_TEST_INPUT_DATA` | `taxcalc.cli.tc.TEST_INPUT_DATA` | ثابت |
| `تاكسكالك_كلي_تك_TEST_INPUT_فيلينام` | `taxcalc.cli.tc.TEST_INPUT_FILENAME` | ثابت |
| `تاكسكالك_كلي_تك_TEST_تاكسير` | `taxcalc.cli.tc.TEST_TAXYEAR` | ثابت |
| `تاكسكالك_كلي_تك_TEST_جدولة_سقلكود` | `taxcalc.cli.tc.TEST_TABULATE_SQLCODE` | ثابت |
| `تاكسكالك_كلي_تك_TEST_جدولة_فيلينام` | `taxcalc.cli.tc.TEST_TABULATE_FILENAME` | ثابت |
| `تاكسكالك_كلي_تك_TEST_دومبدب_فيلينام` | `taxcalc.cli.tc.TEST_DUMPDB_FILENAME` | ثابت |
| `تاكسكالك_كلي_تك_TEST_سقليت_QUERY` | `taxcalc.cli.tc.TEST_SQLITE_QUERY` | ثابت |
| `تاكسكالك_كلي_تك_اكتوال_TEST_فيلينام` | `taxcalc.cli.tc.ACTUAL_TEST_FILENAME` | ثابت |
| `تاكسكالك_كلي_تك_يكسبيكتيد_TEST_اوتبوت` | `taxcalc.cli.tc.EXPECTED_TEST_OUTPUT` | ثابت |
| `تاكسكالك_كلي_تك_يكسبيكتيد_TEST_فيلينام` | `taxcalc.cli.tc.EXPECTED_TEST_FILENAME` | ثابت |
| `تاكسكالك_كونسومبتيون_كونسومبتيون_JSON_START_YEAR` | `taxcalc.consumption.Consumption.JSON_START_YEAR` | ثابت |
| `تاكسكالك_كونسومبتيون_كونسومبتيون_ديفاولتس_FILE_NAME` | `taxcalc.consumption.Consumption.DEFAULTS_FILE_NAME` | ثابت |
| `تاكسكالك_كونسومبتيون_كونسومبتيون_ديفاولتس_FILE_PATH` | `taxcalc.consumption.Consumption.DEFAULTS_FILE_PATH` | ثابت |
| `تاكسكالك_وتيلسبرفت_يبسيلون` | `taxcalc.utilsprvt.EPSILON` | ثابت |
