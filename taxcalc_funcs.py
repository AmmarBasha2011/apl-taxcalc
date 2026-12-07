"""مولّد تلقائياً — مكتبة taxcalc لـ APL.

مكتبة taxcalc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية taxcalc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TAXCALC_FUNCS = {
    "تاكسكالك_باراميتيرس_باراميتيرس": "taxcalc.parameters.Parameters",
    "تاكسكالك_باراميتيرس_باراميتيرس_ادجوست": "taxcalc.parameters.Parameters.adjust",
    "تاكسكالك_باراميتيرس_باراميتيرس_ادجوست_ويث_ينديكسينج": "taxcalc.parameters.Parameters.adjust_with_indexing",
    "تاكسكالك_باراميتيرس_باراميتيرس_جلب_فهرس_معدل": "taxcalc.parameters.Parameters.get_index_rate",
    "تاكسكالك_باراميتيرس_باراميتيرس_ضبط_راتيس": "taxcalc.parameters.Parameters.set_rates",
    "تاكسكالك_باراميتيرس_باراميتيرس_ضبط_سنة": "taxcalc.parameters.Parameters.set_year",
    "تاكسكالك_باراميتيرس_باراميتيرس_مدّد_فونك": "taxcalc.parameters.Parameters.extend_func",
    "تاكسكالك_باراميتيرس_باراميتيرس_ميتاداتا": "taxcalc.parameters.Parameters.metadata",
    "تاكسكالك_باراميتيرس_باراميتيرس_واج_جروث_راتيس": "taxcalc.parameters.Parameters.wage_growth_rates",
    "تاكسكالك_باراميتيرس_باراميتيرس_يرس_ين_ريفيسيون": "taxcalc.parameters.Parameters.years_in_revision",
    "تاكسكالك_باراميتيرس_باراميتيرس_ينفلاتيون_راتيس": "taxcalc.parameters.Parameters.inflation_rates",
    "تاكسكالك_باراميتيرس_باراميتيرس_ينيتياليز": "taxcalc.parameters.Parameters.initialize",
    "تاكسكالك_باراميتيرس_كومباتيبل_بيانات_ستشيما": "taxcalc.parameters.CompatibleDataSchema",
    "تاكسكالك_باراميتيرس_هل_بارامتولس_فورمات": "taxcalc.parameters.is_paramtools_format",
    "تاكسكالك_بوليسي_بوليسي": "taxcalc.policy.Policy",
    "تاكسكالك_بوليسي_بوليسي_اقرأ_جسون_ريفورم": "taxcalc.policy.Policy.read_json_reform",
    "تاكسكالك_بوليسي_بوليسي_باراميتير_قائمة": "taxcalc.policy.Policy.parameter_list",
    "تاكسكالك_بوليسي_بوليسي_رقم_من_يرس": "taxcalc.policy.Policy.number_of_years",
    "تاكسكالك_بوليسي_بوليسي_ضبط_راتيس": "taxcalc.policy.Policy.set_rates",
    "تاكسكالك_بوليسي_بوليسي_يمبليمينت_ريفورم": "taxcalc.policy.Policy.implement_reform",
    "تاكسكالك_بيانات_بيانات": "taxcalc.data.Data",
    "تاكسكالك_بيانات_بيانات_زيرو_اوت_تشانجينج_كالكولاتيد_فارس": "taxcalc.data.Data.zero_out_changing_calculated_vars",
    "تاكسكالك_بيانات_بيانات_ينكريمينت_سنة": "taxcalc.data.Data.increment_year",
    "تاكسكالك_تاكسكالسيو_تاكس_كالك_IO": "taxcalc.taxcalcio.TaxCalcIO",
    "تاكسكالك_تاكسكالسيو_تاكس_كالك_IO_احذف_اوتبوت_فيليس": "taxcalc.taxcalcio.TaxCalcIO.delete_output_files",
    "تاكسكالك_تاكسكالسيو_تاكس_كالك_IO_ادفانك_إلى_سنة": "taxcalc.taxcalcio.TaxCalcIO.advance_to_year",
    "تاكسكالك_تاكسكالسيو_تاكس_كالك_IO_اكتب_بوليسي_بارامس_فيليس": "taxcalc.taxcalcio.TaxCalcIO.write_policy_params_files",
    "تاكسكالك_تاكسكالسيو_تاكس_كالك_IO_اناليز": "taxcalc.taxcalcio.TaxCalcIO.analyze",
    "تاكسكالك_تاكسكالسيو_تاكس_كالك_IO_اوتبوت_فيليباث": "taxcalc.taxcalcio.TaxCalcIO.output_filepath",
    "تاكسكالك_تاكسكالسيو_تاكس_كالك_IO_تاكس_سنة": "taxcalc.taxcalcio.TaxCalcIO.tax_year",
    "تاكسكالك_تاكسكالسيو_تاكس_كالك_IO_فرّغ_فاريابليس": "taxcalc.taxcalcio.TaxCalcIO.dump_variables",
    "تاكسكالك_تاكسكالسيو_تاكس_كالك_IO_ينيت": "taxcalc.taxcalcio.TaxCalcIO.init",
    "تاكسكالك_جروديف_جرو_ديف": "taxcalc.growdiff.GrowDiff",
    "تاكسكالك_جروديف_جرو_ديف_ابلي_إلى": "taxcalc.growdiff.GrowDiff.apply_to",
    "تاكسكالك_جروديف_جرو_ديف_اقرأ_جسون_حدّث": "taxcalc.growdiff.GrowDiff.read_json_update",
    "تاكسكالك_جروديف_جرو_ديف_حدّث_جروديف": "taxcalc.growdiff.GrowDiff.update_growdiff",
    "تاكسكالك_جروديف_جرو_ديف_ضبط_راتيس": "taxcalc.growdiff.GrowDiff.set_rates",
    "تاكسكالك_جروديف_جرو_ديف_يملك_أي_ريسبونس": "taxcalc.growdiff.GrowDiff.has_any_response",
    "تاكسكالك_جروفاكتورس_جرو_فاكتورس": "taxcalc.growfactors.GrowFactors",
    "تاكسكالك_جروفاكتورس_جرو_فاكتورس_بريك_ينفلاتيون_راتيس": "taxcalc.growfactors.GrowFactors.price_inflation_rates",
    "تاكسكالك_جروفاكتورس_جرو_فاكتورس_حدّث": "taxcalc.growfactors.GrowFactors.update",
    "تاكسكالك_جروفاكتورس_جرو_فاكتورس_عامل_قيمة": "taxcalc.growfactors.GrowFactors.factor_value",
    "تاكسكالك_جروفاكتورس_جرو_فاكتورس_واج_جروث_راتيس": "taxcalc.growfactors.GrowFactors.wage_growth_rates",
    "تاكسكالك_ديكوراتورس_إنشاء_ابلي_فونكتيون_نص": "taxcalc.decorators.create_apply_function_string",
    "تاكسكالك_ديكوراتورس_إنشاء_توبليفيل_فونكتيون_نص": "taxcalc.decorators.create_toplevel_function_string",
    "تاكسكالك_ديكوراتورس_ابلي_جيت": "taxcalc.decorators.apply_jit",
    "تاكسكالك_ديكوراتورس_جلب_ريتورن_نود": "taxcalc.decorators.GetReturnNode",
    "تاكسكالك_ديكوراتورس_جلب_ريتورن_نود_فيسيت_ريتورن": "taxcalc.decorators.GetReturnNode.visit_Return",
    "تاكسكالك_ديكوراتورس_كرر_جيت": "taxcalc.decorators.iterate_jit",
    "تاكسكالك_ديكوراتورس_ماك_ابلي_فونكتيون": "taxcalc.decorators.make_apply_function",
    "تاكسكالك_ديكوراتورس_يد_غلاف": "taxcalc.decorators.id_wrapper",
    "تاكسكالك_ريكوردس_ريكوردس": "taxcalc.records.Records",
    "تاكسكالك_ريكوردس_ريكوردس_اقرأ_كبس_بيانات": "taxcalc.records.Records.read_cps_data",
    "تاكسكالك_ريكوردس_ريكوردس_بوف_كونستروكتور": "taxcalc.records.Records.puf_constructor",
    "تاكسكالك_ريكوردس_ريكوردس_تمد_كونستروكتور": "taxcalc.records.Records.tmd_constructor",
    "تاكسكالك_ريكوردس_ريكوردس_كبس_كونستروكتور": "taxcalc.records.Records.cps_constructor",
    "تاكسكالك_ريكوردس_ريكوردس_ينكريمينت_سنة": "taxcalc.records.Records.increment_year",
    "تاكسكالك_كالكفونكتيونس_بينيفيت_بروجرامس": "taxcalc.calcfunctions.BenefitPrograms",
    "تاكسكالك_كالكولاتور_كالكولاتور": "taxcalc.calculator.Calculator",
    "تاكسكالك_كالكولاتور_كالكولاتور_إجمالي_ويغت": "taxcalc.calculator.Calculator.total_weight",
    "تاكسكالك_كالكولاتور_كالكولاتور_اتر_جراف": "taxcalc.calculator.Calculator.atr_graph",
    "تاكسكالك_كالكولاتور_كالكولاتور_ادفانك_إلى_سنة": "taxcalc.calculator.Calculator.advance_to_year",
    "تاكسكالك_كالكولاتور_كالكولاتور_اري": "taxcalc.calculator.Calculator.array",
    "تاكسكالك_كالكولاتور_كالكولاتور_اقرأ_جسون_بارام_وبجيكتس": "taxcalc.calculator.Calculator.read_json_param_objects",
    "تاكسكالك_كالكولاتور_كالكولاتور_بتش_جراف": "taxcalc.calculator.Calculator.pch_graph",
    "تاكسكالك_كالكولاتور_كالكولاتور_بوليسي_بارام": "taxcalc.calculator.Calculator.policy_param",
    "تاكسكالك_كالكولاتور_كالكولاتور_داتافرام": "taxcalc.calculator.Calculator.dataframe",
    "تاكسكالك_كالكولاتور_كالكولاتور_دياجنوستيك_تابل": "taxcalc.calculator.Calculator.diagnostic_table",
    "تاكسكالك_كالكولاتور_كالكولاتور_ديستريبوتيون_تابليس": "taxcalc.calculator.Calculator.distribution_tables",
    "تاكسكالك_كالكولاتور_كالكولاتور_ريستور_ريكوردس": "taxcalc.calculator.Calculator.restore_records",
    "تاكسكالك_كالكولاتور_كالكولاتور_ريفورم_دوكومينتاتيون": "taxcalc.calculator.Calculator.reform_documentation",
    "تاكسكالك_كالكولاتور_كالكولاتور_زيروري": "taxcalc.calculator.Calculator.zeroarray",
    "تاكسكالك_كالكولاتور_كالكولاتور_ستور_ريكوردس": "taxcalc.calculator.Calculator.store_records",
    "تاكسكالك_كالكولاتور_كالكولاتور_سي_افتيرتاكس_ينكوم": "taxcalc.calculator.Calculator.ce_aftertax_income",
    "تاكسكالك_كالكولاتور_كالكولاتور_فرق_تابل": "taxcalc.calculator.Calculator.difference_table",
    "تاكسكالك_كالكولاتور_كالكولاتور_كالك_كل": "taxcalc.calculator.Calculator.calc_all",
    "تاكسكالك_كالكولاتور_كالكولاتور_كونسومب_بارام": "taxcalc.calculator.Calculator.consump_param",
    "تاكسكالك_كالكولاتور_كالكولاتور_كونسومب_بينفال_بارامس": "taxcalc.calculator.Calculator.consump_benval_params",
    "تاكسكالك_كالكولاتور_كالكولاتور_متر": "taxcalc.calculator.Calculator.mtr",
    "تاكسكالك_كالكولاتور_كالكولاتور_متر_جراف": "taxcalc.calculator.Calculator.mtr_graph",
    "تاكسكالك_كالكولاتور_كالكولاتور_ن_65": "taxcalc.calculator.Calculator.n65",
    "تاكسكالك_كالكولاتور_كالكولاتور_ويغتيد_إجمالي": "taxcalc.calculator.Calculator.weighted_total",
    "تاكسكالك_كالكولاتور_كالكولاتور_ينكاري": "taxcalc.calculator.Calculator.incarray",
    "تاكسكالك_كالكولاتور_كالكولاتور_ينكريمينت_سنة": "taxcalc.calculator.Calculator.increment_year",
    "تاكسكالك_كلي_تك_كلي_تك_مين": "taxcalc.cli.tc.cli_tc_main",
    "تاكسكالك_كونسومبتيون_كونسومبتيون": "taxcalc.consumption.Consumption",
    "تاكسكالك_كونسومبتيون_كونسومبتيون_اقرأ_جسون_حدّث": "taxcalc.consumption.Consumption.read_json_update",
    "تاكسكالك_كونسومبتيون_كونسومبتيون_بينفال_بارامس": "taxcalc.consumption.Consumption.benval_params",
    "تاكسكالك_كونسومبتيون_كونسومبتيون_حدّث_كونسومبتيون": "taxcalc.consumption.Consumption.update_consumption",
    "تاكسكالك_كونسومبتيون_كونسومبتيون_ريسبونس": "taxcalc.consumption.Consumption.response",
    "تاكسكالك_كونسومبتيون_كونسومبتيون_ضبط_راتيس": "taxcalc.consumption.Consumption.set_rates",
    "تاكسكالك_كونسومبتيون_كونسومبتيون_يملك_ريسبونس": "taxcalc.consumption.Consumption.has_response",
    "تاكسكالك_وتيلس_أضف_كوانتيل_تابل_رو_فاريابل": "taxcalc.utils.add_quantile_table_row_variable",
    "تاكسكالك_وتيلس_أضف_ينكوم_تابل_رو_فاريابل": "taxcalc.utils.add_income_table_row_variable",
    "تاكسكالك_وتيلس_إنشاء_دياجنوستيك_تابل": "taxcalc.utils.create_diagnostic_table",
    "تاكسكالك_وتيلس_إنشاء_ديستريبوتيون_تابل": "taxcalc.utils.create_distribution_table",
    "تاكسكالك_وتيلس_إنشاء_فرق_تابل": "taxcalc.utils.create_difference_table",
    "تاكسكالك_وتيلس_اتر_جراف_بيانات": "taxcalc.utils.atr_graph_data",
    "تاكسكالك_وتيلس_احذف_ملف": "taxcalc.utils.delete_file",
    "تاكسكالك_وتيلس_اقرأ_يج_جسون": "taxcalc.utils.read_egg_json",
    "تاكسكالك_وتيلس_اقرأ_يج_كسف": "taxcalc.utils.read_egg_csv",
    "تاكسكالك_وتيلس_اكتب_جراف_ملف": "taxcalc.utils.write_graph_file",
    "تاكسكالك_وتيلس_بتش_جراف_بلوت": "taxcalc.utils.pch_graph_plot",
    "تاكسكالك_وتيلس_بتش_جراف_بيانات": "taxcalc.utils.pch_graph_data",
    "تاكسكالك_وتيلس_بوتستراب_سي_سي": "taxcalc.utils.bootstrap_se_ci",
    "تاكسكالك_وتيلس_جسون_إلى_قاموس": "taxcalc.utils.json_to_dict",
    "تاكسكالك_وتيلس_جلب_سومس": "taxcalc.utils.get_sums",
    "تاكسكالك_وتيلس_سي_افتيرتاكس_يكسبانديد_ينكوم": "taxcalc.utils.ce_aftertax_expanded_income",
    "تاكسكالك_وتيلس_سيرتينتي_يكويفالينت": "taxcalc.utils.certainty_equivalent",
    "تاكسكالك_وتيلس_كستر_جراف_بلوت": "taxcalc.utils.xtr_graph_plot",
    "تاكسكالك_وتيلس_متر_جراف_بيانات": "taxcalc.utils.mtr_graph_data",
    "تاكسكالك_وتيلس_ونويغتيد_مجموع": "taxcalc.utils.unweighted_sum",
    "تاكسكالك_وتيلس_ويغتيد_مجموع": "taxcalc.utils.weighted_sum",
    "تاكسكالك_وتيلس_يسويلاستيك_وتيليتي_فونكتيون": "taxcalc.utils.isoelastic_utility_function",
    "تاكسكالك_وتيلس_يكسبيكتيد_وتيليتي": "taxcalc.utils.expected_utility",
    "تاكسكالك_وتيلسبرفت_اجي_ويغتيد": "taxcalc.utilsprvt.agi_weighted",
    "تاكسكالك_وتيلسبرفت_واج_ويغتيد": "taxcalc.utilsprvt.wage_weighted",
    "تاكسكالك_وتيلسبرفت_ويغتيد_متوسط": "taxcalc.utilsprvt.weighted_mean",
    "تاكسكالك_وتيلسبرفت_يكسبانديد_ينكوم_ويغتيد": "taxcalc.utilsprvt.expanded_income_weighted",
}

TAXCALC_CONSTS = {
    "تاكسكالك_بوليسي_بوليسي_JSON_START_YEAR": "taxcalc.policy.Policy.JSON_START_YEAR",
    "تاكسكالك_بوليسي_بوليسي_LAST_KNOWN_YEAR": "taxcalc.policy.Policy.LAST_KNOWN_YEAR",
    "تاكسكالك_بوليسي_بوليسي_LAST_بودجيت_YEAR": "taxcalc.policy.Policy.LAST_BUDGET_YEAR",
    "تاكسكالك_بوليسي_بوليسي_ديفاولتس_FILE_NAME": "taxcalc.policy.Policy.DEFAULTS_FILE_NAME",
    "تاكسكالك_بوليسي_بوليسي_ديفاولتس_FILE_PATH": "taxcalc.policy.Policy.DEFAULTS_FILE_PATH",
    "تاكسكالك_جروديف_جرو_ديف_JSON_START_YEAR": "taxcalc.growdiff.GrowDiff.JSON_START_YEAR",
    "تاكسكالك_جروديف_جرو_ديف_ديفاولتس_FILE_NAME": "taxcalc.growdiff.GrowDiff.DEFAULTS_FILE_NAME",
    "تاكسكالك_جروديف_جرو_ديف_ديفاولتس_FILE_PATH": "taxcalc.growdiff.GrowDiff.DEFAULTS_FILE_PATH",
    "تاكسكالك_جروفاكتورس_جرو_فاكتورس_FILE_PATH": "taxcalc.growfactors.GrowFactors.FILE_PATH",
    "تاكسكالك_ديكوراتورس_DO_JIT": "taxcalc.decorators.DO_JIT",
    "تاكسكالك_ريكوردس_ريكوردس_CODE_PATH": "taxcalc.records.Records.CODE_PATH",
    "تاكسكالك_ريكوردس_ريكوردس_بوفكسف_YEAR": "taxcalc.records.Records.PUFCSV_YEAR",
    "تاكسكالك_ريكوردس_ريكوردس_تمدكسف_YEAR": "taxcalc.records.Records.TMDCSV_YEAR",
    "تاكسكالك_ريكوردس_ريكوردس_فارينفو_FILE_NAME": "taxcalc.records.Records.VARINFO_FILE_NAME",
    "تاكسكالك_ريكوردس_ريكوردس_فارينفو_FILE_PATH": "taxcalc.records.Records.VARINFO_FILE_PATH",
    "تاكسكالك_ريكوردس_ريكوردس_كبسكسف_YEAR": "taxcalc.records.Records.CPSCSV_YEAR",
    "تاكسكالك_كلي_تك_TEST_INPUT_DATA": "taxcalc.cli.tc.TEST_INPUT_DATA",
    "تاكسكالك_كلي_تك_TEST_INPUT_فيلينام": "taxcalc.cli.tc.TEST_INPUT_FILENAME",
    "تاكسكالك_كلي_تك_TEST_تاكسير": "taxcalc.cli.tc.TEST_TAXYEAR",
    "تاكسكالك_كلي_تك_TEST_جدولة_سقلكود": "taxcalc.cli.tc.TEST_TABULATE_SQLCODE",
    "تاكسكالك_كلي_تك_TEST_جدولة_فيلينام": "taxcalc.cli.tc.TEST_TABULATE_FILENAME",
    "تاكسكالك_كلي_تك_TEST_دومبدب_فيلينام": "taxcalc.cli.tc.TEST_DUMPDB_FILENAME",
    "تاكسكالك_كلي_تك_TEST_سقليت_QUERY": "taxcalc.cli.tc.TEST_SQLITE_QUERY",
    "تاكسكالك_كلي_تك_اكتوال_TEST_فيلينام": "taxcalc.cli.tc.ACTUAL_TEST_FILENAME",
    "تاكسكالك_كلي_تك_يكسبيكتيد_TEST_اوتبوت": "taxcalc.cli.tc.EXPECTED_TEST_OUTPUT",
    "تاكسكالك_كلي_تك_يكسبيكتيد_TEST_فيلينام": "taxcalc.cli.tc.EXPECTED_TEST_FILENAME",
    "تاكسكالك_كونسومبتيون_كونسومبتيون_JSON_START_YEAR": "taxcalc.consumption.Consumption.JSON_START_YEAR",
    "تاكسكالك_كونسومبتيون_كونسومبتيون_ديفاولتس_FILE_NAME": "taxcalc.consumption.Consumption.DEFAULTS_FILE_NAME",
    "تاكسكالك_كونسومبتيون_كونسومبتيون_ديفاولتس_FILE_PATH": "taxcalc.consumption.Consumption.DEFAULTS_FILE_PATH",
    "تاكسكالك_وتيلسبرفت_يبسيلون": "taxcalc.utilsprvt.EPSILON",
}

IMPORT_MODULES = ['taxcalc', 'taxcalc.calcfunctions', 'taxcalc.calculator', 'taxcalc.cli.tc', 'taxcalc.consumption', 'taxcalc.data', 'taxcalc.decorators', 'taxcalc.growdiff', 'taxcalc.growfactors', 'taxcalc.parameters', 'taxcalc.policy', 'taxcalc.records', 'taxcalc.taxcalcio', 'taxcalc.utils', 'taxcalc.utilsprvt']
IMPORT_CHECK = r"(?<![\w.])(?:taxcalc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TAXCALC_HELP = [
    "# taxcalc - مكتبة taxcalc للغة APL",
]

_TAXCALC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _taxcalc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TAXCALC_CONSTS:
        return TAXCALC_CONSTS[word]
    if word in TAXCALC_FUNCS:
        return TAXCALC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TAXCALC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TAXCALC_TOKEN.sub(_taxcalc_replace, text)
