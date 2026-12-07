"""مولّد تلقائياً — مكتبة allure_pytest_bdd لـ APL.

مكتبة allure_pytest_bdd للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية allure_pytest_bdd، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALLURE_PYTEST_BDD_FUNCS = {
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_بيتيست_بد_ابي_هوكس": "allure_pytest_bdd.allure_api_listener.AllurePytestBddApiHooks",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_بيتيست_بد_ابي_هوكس_أضف_باراميتير": "allure_pytest_bdd.allure_api_listener.AllurePytestBddApiHooks.add_parameter",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_بيتيست_بد_ابي_هوكس_أضف_تيتل": "allure_pytest_bdd.allure_api_listener.AllurePytestBddApiHooks.add_title",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_بيتيست_بد_ابي_هوكس_أضف_ديسكريبتيون": "allure_pytest_bdd.allure_api_listener.AllurePytestBddApiHooks.add_description",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_بيتيست_بد_ابي_هوكس_أضف_ديسكريبتيون_هتمل": "allure_pytest_bdd.allure_api_listener.AllurePytestBddApiHooks.add_description_html",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_بيتيست_بد_ابي_هوكس_أضف_لابيل": "allure_pytest_bdd.allure_api_listener.AllurePytestBddApiHooks.add_label",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_بيتيست_بد_ابي_هوكس_أضف_لينك": "allure_pytest_bdd.allure_api_listener.AllurePytestBddApiHooks.add_link",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_بيتيست_بد_ابي_هوكس_إيقاف_ستيب": "allure_pytest_bdd.allure_api_listener.AllurePytestBddApiHooks.stop_step",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_بيتيست_بد_ابي_هوكس_اتاتش_بيانات": "allure_pytest_bdd.allure_api_listener.AllurePytestBddApiHooks.attach_data",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_بيتيست_بد_ابي_هوكس_اتاتش_ملف": "allure_pytest_bdd.allure_api_listener.AllurePytestBddApiHooks.attach_file",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_بيتيست_بد_ابي_هوكس_بدء_ستيب": "allure_pytest_bdd.allure_api_listener.AllurePytestBddApiHooks.start_step",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_بيتيست_بد_ابي_هوكس_جلوبال_اتاتش_بيانات": "allure_pytest_bdd.allure_api_listener.AllurePytestBddApiHooks.global_attach_data",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_بيتيست_بد_ابي_هوكس_جلوبال_اتاتش_ملف": "allure_pytest_bdd.allure_api_listener.AllurePytestBddApiHooks.global_attach_file",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_بيتيست_بد_ابي_هوكس_جلوبال_خطأ": "allure_pytest_bdd.allure_api_listener.AllurePytestBddApiHooks.global_error",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_بيتيست_بد_ابي_هوكس_ديكورات_اس_تيتل": "allure_pytest_bdd.allure_api_listener.AllurePytestBddApiHooks.decorate_as_title",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_بيتيست_بد_ابي_هوكس_ديكورات_اس_ديسكريبتيون": "allure_pytest_bdd.allure_api_listener.AllurePytestBddApiHooks.decorate_as_description",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_بيتيست_بد_ابي_هوكس_ديكورات_اس_ديسكريبتيون_هتمل": "allure_pytest_bdd.allure_api_listener.AllurePytestBddApiHooks.decorate_as_description_html",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_بيتيست_بد_ابي_هوكس_ديكورات_اس_لابيل": "allure_pytest_bdd.allure_api_listener.AllurePytestBddApiHooks.decorate_as_label",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_بيتيست_بد_ابي_هوكس_ديكورات_اس_لينك": "allure_pytest_bdd.allure_api_listener.AllurePytestBddApiHooks.decorate_as_link",
    "الور_بيتيست_بد_بلوجين_بيتيست_ادوبتيون": "allure_pytest_bdd.plugin.pytest_addoption",
    "الور_بيتيست_بد_بلوجين_بيتيست_كونفيجور": "allure_pytest_bdd.plugin.pytest_configure",
    "الور_بيتيست_بد_بلوجين_ريجيستير_ماركس": "allure_pytest_bdd.plugin.register_marks",
    "الور_بيتيست_بد_بلوجين_كلينوب_فاكتوري": "allure_pytest_bdd.plugin.cleanup_factory",
    "الور_بيتيست_بد_بيتيست_بد_ليستينير_بيتيست_BDD_ليستينير": "allure_pytest_bdd.pytest_bdd_listener.PytestBDDListener",
    "الور_بيتيست_بد_بيتيست_بد_ليستينير_بيتيست_BDD_ليستينير_بيتيست_بد_بعد_ستيب": "allure_pytest_bdd.pytest_bdd_listener.PytestBDDListener.pytest_bdd_after_step",
    "الور_بيتيست_بد_بيتيست_بد_ليستينير_بيتيست_BDD_ليستينير_بيتيست_بد_بعد_سيناريو": "allure_pytest_bdd.pytest_bdd_listener.PytestBDDListener.pytest_bdd_after_scenario",
    "الور_بيتيست_بد_بيتيست_بد_ليستينير_بيتيست_BDD_ليستينير_بيتيست_بد_ستيب_خطأ": "allure_pytest_bdd.pytest_bdd_listener.PytestBDDListener.pytest_bdd_step_error",
    "الور_بيتيست_بد_بيتيست_بد_ليستينير_بيتيست_BDD_ليستينير_بيتيست_بد_ستيب_فونك_لوكوب_خطأ": "allure_pytest_bdd.pytest_bdd_listener.PytestBDDListener.pytest_bdd_step_func_lookup_error",
    "الور_بيتيست_بد_بيتيست_بد_ليستينير_بيتيست_BDD_ليستينير_بيتيست_بد_قبل_ستيب": "allure_pytest_bdd.pytest_bdd_listener.PytestBDDListener.pytest_bdd_before_step",
    "الور_بيتيست_بد_بيتيست_بد_ليستينير_بيتيست_BDD_ليستينير_بيتيست_بد_قبل_ستيب_استدعاء": "allure_pytest_bdd.pytest_bdd_listener.PytestBDDListener.pytest_bdd_before_step_call",
    "الور_بيتيست_بد_بيتيست_بد_ليستينير_بيتيست_BDD_ليستينير_بيتيست_بد_قبل_سيناريو": "allure_pytest_bdd.pytest_bdd_listener.PytestBDDListener.pytest_bdd_before_scenario",
    "الور_بيتيست_بد_بيتيست_بد_ليستينير_بيتيست_BDD_ليستينير_بيتيست_رونتيست_ماكيريبورت": "allure_pytest_bdd.pytest_bdd_listener.PytestBDDListener.pytest_runtest_makereport",
    "الور_بيتيست_بد_ستوراج_الور_بيتيست_بد_تيست_بيانات": "allure_pytest_bdd.storage.AllurePytestBddTestData",
    "الور_بيتيست_بد_ستوراج_جلب_تيست_بيانات": "allure_pytest_bdd.storage.get_test_data",
    "الور_بيتيست_بد_ستوراج_جلب_سافيد_بارامس": "allure_pytest_bdd.storage.get_saved_params",
    "الور_بيتيست_بد_ستوراج_ساف_تيست_بيانات": "allure_pytest_bdd.storage.save_test_data",
    "الور_بيتيست_بد_ستوراج_ساف_ريبورتيد_ستيب": "allure_pytest_bdd.storage.save_reported_step",
    "الور_بيتيست_بد_ستوراج_ساف_يكسينفو": "allure_pytest_bdd.storage.save_excinfo",
    "الور_بيتيست_بد_ستيبس_أضف_ستيب_باراميتيرس": "allure_pytest_bdd.steps.add_step_parameters",
    "الور_بيتيست_بد_ستيبس_إيقاف_ستيب": "allure_pytest_bdd.steps.stop_step",
    "الور_بيتيست_بد_ستيبس_إيقاف_غيركين_ستيب": "allure_pytest_bdd.steps.stop_gherkin_step",
    "الور_بيتيست_بد_ستيبس_بدء_ستيب": "allure_pytest_bdd.steps.start_step",
    "الور_بيتيست_بد_ستيبس_بدء_غيركين_ستيب": "allure_pytest_bdd.steps.start_gherkin_step",
    "الور_بيتيست_بد_ستيبس_بروسيس_غيركين_ستيب_ارجس": "allure_pytest_bdd.steps.process_gherkin_step_args",
    "الور_بيتيست_بد_ستيبس_تري_اتاتش_داتاتابل": "allure_pytest_bdd.steps.try_attach_datatable",
    "الور_بيتيست_بد_ستيبس_تري_اتاتش_دوكسترينج": "allure_pytest_bdd.steps.try_attach_docstring",
    "الور_بيتيست_بد_ستيبس_جلب_الور_تيتل_من_ستيب": "allure_pytest_bdd.steps.get_allure_title_of_step",
    "الور_بيتيست_بد_ستيبس_جلب_ستيب_اسم": "allure_pytest_bdd.steps.get_step_name",
    "الور_بيتيست_بد_ستيبس_جلب_ستيب_ويد": "allure_pytest_bdd.steps.get_step_uuid",
    "الور_بيتيست_بد_ستيبس_حدّث_ستيب_اسم": "allure_pytest_bdd.steps.update_step_name",
    "الور_بيتيست_بد_ستيبس_ريبورت_ريمينينج_ستيبس": "allure_pytest_bdd.steps.report_remaining_steps",
    "الور_بيتيست_بد_ستيبس_ريبورت_ونديفينيد_ستيب": "allure_pytest_bdd.steps.report_undefined_step",
    "الور_بيتيست_بد_ستيبس_هل_داتاتابل": "allure_pytest_bdd.steps.is_datatable",
    "الور_بيتيست_بد_ستيبس_ينسور_غيركين_ستيب_ريبورتيد": "allure_pytest_bdd.steps.ensure_gherkin_step_reported",
    "الور_بيتيست_بد_وتيلس_ابلي_لينك_باتيرن": "allure_pytest_bdd.utils.apply_link_pattern",
    "الور_بيتيست_بد_وتيلس_اتاتش_بيانات": "allure_pytest_bdd.utils.attach_data",
    "الور_بيتيست_بد_وتيلس_اتاتش_ملف": "allure_pytest_bdd.utils.attach_file",
    "الور_بيتيست_بد_وتيلس_بوست_بروسيس_تيست_نتيجة": "allure_pytest_bdd.utils.post_process_test_result",
    "الور_بيتيست_بد_وتيلس_تكرار_افتراضي_لابيلس": "allure_pytest_bdd.utils.iter_default_labels",
    "الور_بيتيست_بد_وتيلس_تكرار_بيتيست_تاجس": "allure_pytest_bdd.utils.iter_pytest_tags",
    "الور_بيتيست_بد_وتيلس_تكرار_بيتيست_لابيلس": "allure_pytest_bdd.utils.iter_pytest_labels",
    "الور_بيتيست_بد_وتيلس_تكرار_كل_لابيلس": "allure_pytest_bdd.utils.iter_all_labels",
    "الور_بيتيست_بد_وتيلس_تكرار_كل_لينكس": "allure_pytest_bdd.utils.iter_all_links",
    "الور_بيتيست_بد_وتيلس_تكرار_لابيل_قيم": "allure_pytest_bdd.utils.iter_label_values",
    "الور_بيتيست_بد_وتيلس_جلب_الور_تيتل": "allure_pytest_bdd.utils.get_allure_title",
    "الور_بيتيست_بد_وتيلس_جلب_الور_تيتل_من_تيست": "allure_pytest_bdd.utils.get_allure_title_of_test",
    "الور_بيتيست_بد_وتيلس_جلب_الور_ديسكريبتيون": "allure_pytest_bdd.utils.get_allure_description",
    "الور_بيتيست_بد_وتيلس_جلب_الور_ديسكريبتيون_هتمل": "allure_pytest_bdd.utils.get_allure_description_html",
    "الور_بيتيست_بد_وتيلس_جلب_الور_لابيلس": "allure_pytest_bdd.utils.get_allure_labels",
    "الور_بيتيست_بد_وتيلس_جلب_الور_لينكس": "allure_pytest_bdd.utils.get_allure_links",
    "الور_بيتيست_بد_وتيلس_جلب_اوتلين_بارامس": "allure_pytest_bdd.utils.get_outline_params",
    "الور_بيتيست_بد_وتيلس_جلب_بيتيست_بارامس": "allure_pytest_bdd.utils.get_pytest_params",
    "الور_بيتيست_بد_وتيلس_جلب_بيتيست_ريبورت_ستاتوس": "allure_pytest_bdd.utils.get_pytest_report_status",
    "الور_بيتيست_بد_وتيلس_جلب_تيتل_مسار": "allure_pytest_bdd.utils.get_title_path",
    "الور_بيتيست_بد_وتيلس_جلب_تيست_اسم": "allure_pytest_bdd.utils.get_test_name",
    "الور_بيتيست_بد_وتيلس_جلب_روتدير": "allure_pytest_bdd.utils.get_rootdir",
    "الور_بيتيست_بد_وتيلس_جلب_ستاتوس": "allure_pytest_bdd.utils.get_status",
    "الور_بيتيست_بد_وتيلس_جلب_ستاتوس_ديتيلس": "allure_pytest_bdd.utils.get_status_details",
    "الور_بيتيست_بد_وتيلس_جلب_سيناريو_ستاتوس_ديتيلس": "allure_pytest_bdd.utils.get_scenario_status_details",
    "الور_بيتيست_بد_وتيلس_جلب_فول_اسم": "allure_pytest_bdd.utils.get_full_name",
    "الور_بيتيست_بد_وتيلس_جلب_لينك_باتيرنس": "allure_pytest_bdd.utils.get_link_patterns",
    "الور_بيتيست_بد_وتيلس_جلب_ماركير_قيمة": "allure_pytest_bdd.utils.get_marker_value",
    "الور_بيتيست_بد_وتيلس_جلب_هيستوري_يد": "allure_pytest_bdd.utils.get_history_id",
    "الور_بيتيست_بد_وتيلس_جلوبال_اتاتش_بيانات": "allure_pytest_bdd.utils.global_attach_data",
    "الور_بيتيست_بد_وتيلس_جلوبال_اتاتش_ملف": "allure_pytest_bdd.utils.global_attach_file",
    "الور_بيتيست_بد_وتيلس_جلوبال_خطأ": "allure_pytest_bdd.utils.global_error",
    "الور_بيتيست_بد_وتيلس_شاولد_كونفيرت_مارك_إلى_تاج": "allure_pytest_bdd.utils.should_convert_mark_to_tag",
    "الور_بيتيست_بد_وتيلس_فورمات_كسف": "allure_pytest_bdd.utils.format_csv",
    "الور_بيتيست_بد_وتيلس_كونفيرت_بارامس": "allure_pytest_bdd.utils.convert_params",
    "الور_بيتيست_بد_وتيلس_كونفيرت_لابيلس": "allure_pytest_bdd.utils.convert_labels",
    "الور_بيتيست_بد_وتيلس_كونفيرت_لينكس": "allure_pytest_bdd.utils.convert_links",
    "الور_بيتيست_بد_وتيلس_هل_رونتيم_كسفيل": "allure_pytest_bdd.utils.is_runtime_xfail",
    "الور_بيتيست_بد_وتيلس_هل_ورل": "allure_pytest_bdd.utils.is_url",
    "الور_بيتيست_بد_وتيلس_يكستراكت_ديسكريبتيون": "allure_pytest_bdd.utils.extract_description",
    "الور_بيتيست_بد_وتيلس_ينتيربولات": "allure_pytest_bdd.utils.interpolate",
}

ALLURE_PYTEST_BDD_CONSTS = {
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_LABEL_MARK": "allure_pytest_bdd.allure_api_listener.ALLURE_LABEL_MARK",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_LINK_MARK": "allure_pytest_bdd.allure_api_listener.ALLURE_LINK_MARK",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_TITLE_ATTR": "allure_pytest_bdd.allure_api_listener.ALLURE_TITLE_ATTR",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_ديسكريبتيون_HTML_MARK": "allure_pytest_bdd.allure_api_listener.ALLURE_DESCRIPTION_HTML_MARK",
    "الور_بيتيست_بد_الور_ابي_ليستينير_الور_ديسكريبتيون_MARK": "allure_pytest_bdd.allure_api_listener.ALLURE_DESCRIPTION_MARK",
    "الور_بيتيست_بد_بلوجين_الور_LABEL_MARK": "allure_pytest_bdd.plugin.ALLURE_LABEL_MARK",
    "الور_بيتيست_بد_بلوجين_الور_LINK_MARK": "allure_pytest_bdd.plugin.ALLURE_LINK_MARK",
    "الور_بيتيست_بد_بلوجين_الور_ديسكريبتيون_HTML_MARK": "allure_pytest_bdd.plugin.ALLURE_DESCRIPTION_HTML_MARK",
    "الور_بيتيست_بد_بلوجين_الور_ديسكريبتيون_MARK": "allure_pytest_bdd.plugin.ALLURE_DESCRIPTION_MARK",
    "الور_بيتيست_بد_وتيلس_الور_LABEL_MARK": "allure_pytest_bdd.utils.ALLURE_LABEL_MARK",
    "الور_بيتيست_بد_وتيلس_الور_LINK_MARK": "allure_pytest_bdd.utils.ALLURE_LINK_MARK",
    "الور_بيتيست_بد_وتيلس_الور_TITLE_ATTR": "allure_pytest_bdd.utils.ALLURE_TITLE_ATTR",
    "الور_بيتيست_بد_وتيلس_الور_ديسكريبتيون_HTML_MARK": "allure_pytest_bdd.utils.ALLURE_DESCRIPTION_HTML_MARK",
    "الور_بيتيست_بد_وتيلس_الور_ديسكريبتيون_MARK": "allure_pytest_bdd.utils.ALLURE_DESCRIPTION_MARK",
}

IMPORT_MODULES = ['allure_pytest_bdd', 'allure_pytest_bdd.allure_api_listener', 'allure_pytest_bdd.plugin', 'allure_pytest_bdd.pytest_bdd_listener', 'allure_pytest_bdd.steps', 'allure_pytest_bdd.storage', 'allure_pytest_bdd.utils']
IMPORT_CHECK = r"(?<![\w.])(?:allure_pytest_bdd)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALLURE_PYTEST_BDD_HELP = [
    "# allure_pytest_bdd - مكتبة allure_pytest_bdd للغة APL",
]

_ALLURE_PYTEST_BDD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _allure_pytest_bdd_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALLURE_PYTEST_BDD_CONSTS:
        return ALLURE_PYTEST_BDD_CONSTS[word]
    if word in ALLURE_PYTEST_BDD_FUNCS:
        return ALLURE_PYTEST_BDD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALLURE_PYTEST_BDD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALLURE_PYTEST_BDD_TOKEN.sub(_allure_pytest_bdd_replace, text)
