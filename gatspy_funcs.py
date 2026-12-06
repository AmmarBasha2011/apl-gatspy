"""مولّد تلقائياً — مكتبة gatspy لـ APL.

مكتبة gatspy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gatspy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GATSPY_FUNCS = {
    "جاتسبي_بيريوديك_ترينديد_لومب_سكارجل_ترينديد_لومب_سكارجل": "gatspy.periodic.trended_lomb_scargle.TrendedLombScargle",
    "جاتسبي_بيريوديك_تيمبلات_موديلير_RR_ليراي_تيمبلات_موديلير": "gatspy.periodic.template_modeler.RRLyraeTemplateModeler",
    "جاتسبي_بيريوديك_تيمبلات_موديلير_RR_ليراي_تيمبلات_موديلير_مولتيباند": "gatspy.periodic.template_modeler.RRLyraeTemplateModelerMultiband",
    "جاتسبي_بيريوديك_تيمبلات_موديلير_أساس_تيمبلات_موديلير": "gatspy.periodic.template_modeler.BaseTemplateModeler",
    "جاتسبي_بيريوديك_سوبيرسموثير_سوبير_سموثير": "gatspy.periodic.supersmoother.SuperSmoother",
    "جاتسبي_بيريوديك_سوبيرسموثير_سوبير_سموثير_مولتيباند": "gatspy.periodic.supersmoother.SuperSmootherMultiband",
    "جاتسبي_بيريوديك_لومب_سكارجل_فاست_بيتسيل": "gatspy.periodic.lomb_scargle_fast.bitceil",
    "جاتسبي_بيريوديك_لومب_سكارجل_فاست_تريج_مجموع": "gatspy.periodic.lomb_scargle_fast.trig_sum",
    "جاتسبي_بيريوديك_لومب_سكارجل_فاست_فاكتوريال": "gatspy.periodic.lomb_scargle_fast.factorial",
    "جاتسبي_بيريوديك_لومب_سكارجل_فاست_لومب_سكارجل_فاست": "gatspy.periodic.lomb_scargle_fast.LombScargleFast",
    "جاتسبي_بيريوديك_لومب_سكارجل_فاست_لومب_سكارجل_فاست_2": "gatspy.periodic.lomb_scargle_fast.lomb_scargle_fast",
    "جاتسبي_بيريوديك_لومب_سكارجل_فاست_يكستيربولات": "gatspy.periodic.lomb_scargle_fast.extirpolate",
    "جاتسبي_بيريوديك_لومب_سكارجل_لومب_سكارجل": "gatspy.periodic.lomb_scargle.LombScargle",
    "جاتسبي_بيريوديك_لومب_سكارجل_لومب_سكارجل_استرو_ML": "gatspy.periodic.lomb_scargle.LombScargleAstroML",
    "جاتسبي_بيريوديك_لومب_سكارجل_مولتيباند_لومب_سكارجل_مولتيباند": "gatspy.periodic.lomb_scargle_multiband.LombScargleMultiband",
    "جاتسبي_بيريوديك_لومب_سكارجل_مولتيباند_لومب_سكارجل_مولتيباند_فاست": "gatspy.periodic.lomb_scargle_multiband.LombScargleMultibandFast",
    "جاتسبي_بيريوديك_موديلير_بيريوديك_موديلير": "gatspy.periodic.modeler.PeriodicModeler",
    "جاتسبي_بيريوديك_موديلير_بيريوديك_موديلير_بريديكت": "gatspy.periodic.modeler.PeriodicModeler.predict",
    "جاتسبي_بيريوديك_موديلير_بيريوديك_موديلير_بيريودوجرام": "gatspy.periodic.modeler.PeriodicModeler.periodogram",
    "جاتسبي_بيريوديك_موديلير_بيريوديك_موديلير_بيريودوجرام_اوتو": "gatspy.periodic.modeler.PeriodicModeler.periodogram_auto",
    "جاتسبي_بيريوديك_موديلير_بيريوديك_موديلير_جد_بيست_بيريودس": "gatspy.periodic.modeler.PeriodicModeler.find_best_periods",
    "جاتسبي_بيريوديك_موديلير_بيريوديك_موديلير_سكور": "gatspy.periodic.modeler.PeriodicModeler.score",
    "جاتسبي_بيريوديك_موديلير_بيريوديك_موديلير_سكور_فريكوينسي_جريد": "gatspy.periodic.modeler.PeriodicModeler.score_frequency_grid",
    "جاتسبي_بيريوديك_موديلير_بيريوديك_موديلير_فيت": "gatspy.periodic.modeler.PeriodicModeler.fit",
    "جاتسبي_بيريوديك_موديلير_بيريوديك_موديلير_مولتيباند": "gatspy.periodic.modeler.PeriodicModelerMultiband",
    "جاتسبي_بيريوديك_موديلير_بيريوديك_موديلير_مولتيباند_بريديكت": "gatspy.periodic.modeler.PeriodicModelerMultiband.predict",
    "جاتسبي_بيريوديك_موديلير_بيريوديك_موديلير_مولتيباند_فيت": "gatspy.periodic.modeler.PeriodicModelerMultiband.fit",
    "جاتسبي_بيريوديك_نيف_مولتيباند_نمط_ين_مدى": "gatspy.periodic.naive_multiband.mode_in_range",
    "جاتسبي_بيريوديك_نيف_مولتيباند_نيف_مولتيباند": "gatspy.periodic.naive_multiband.NaiveMultiband",
    "جاتسبي_بيريوديك_نيف_مولتيباند_نيف_مولتيباند_بيست_بيريودس": "gatspy.periodic.naive_multiband.NaiveMultiband.best_periods",
    "جاتسبي_بيريوديك_نيف_مولتيباند_نيف_مولتيباند_سكوريس": "gatspy.periodic.naive_multiband.NaiveMultiband.scores",
    "جاتسبي_بيريوديك_وبتيميزير_بيريوديك_وبتيميزير": "gatspy.periodic.optimizer.PeriodicOptimizer",
    "جاتسبي_بيريوديك_وبتيميزير_بيريوديك_وبتيميزير_بيست_بيريود": "gatspy.periodic.optimizer.PeriodicOptimizer.best_period",
    "جاتسبي_بيريوديك_وبتيميزير_بيريوديك_وبتيميزير_جد_بيست_بيريودس": "gatspy.periodic.optimizer.PeriodicOptimizer.find_best_periods",
    "جاتسبي_بيريوديك_وبتيميزير_لينير_سكان_وبتيميزير": "gatspy.periodic.optimizer.LinearScanOptimizer",
    "جاتسبي_بيريوديك_وبتيميزير_لينير_سكان_وبتيميزير_جد_بيست_بيريودس": "gatspy.periodic.optimizer.LinearScanOptimizer.find_best_periods",
    "جاتسبي_بيريوديك_وبتيميزير_لينير_سكان_وبتيميزير_ضبط": "gatspy.periodic.optimizer.LinearScanOptimizer.set",
    "جاتسبي_بيريوديك_وبتيميزير_لينير_سكان_وبتيميزير_كومبوت_جريد_حجم": "gatspy.periodic.optimizer.LinearScanOptimizer.compute_grid_size",
    "جاتسبي_داتاسيتس_رليراي_RR_ليراي_LC": "gatspy.datasets.rrlyrae.RRLyraeLC",
    "جاتسبي_داتاسيتس_رليراي_RR_ليراي_LC_جلب_ليغتكورف": "gatspy.datasets.rrlyrae.RRLyraeLC.get_lightcurve",
    "جاتسبي_داتاسيتس_رليراي_RR_ليراي_LC_جلب_ميتاداتا": "gatspy.datasets.rrlyrae.RRLyraeLC.get_metadata",
    "جاتسبي_داتاسيتس_رليراي_RR_ليراي_LC_جلب_وبسميتا": "gatspy.datasets.rrlyrae.RRLyraeLC.get_obsmeta",
    "جاتسبي_داتاسيتس_رليراي_RR_ليراي_تيمبلاتيس": "gatspy.datasets.rrlyrae.RRLyraeTemplates",
    "جاتسبي_داتاسيتس_رليراي_RR_ليراي_تيمبلاتيس_جلب_تيمبلات": "gatspy.datasets.rrlyrae.RRLyraeTemplates.get_template",
    "جاتسبي_داتاسيتس_رليراي_بارتيال_RR_ليراي_LC": "gatspy.datasets.rrlyrae.PartialRRLyraeLC",
    "جاتسبي_داتاسيتس_رليراي_بارتيال_RR_ليراي_LC_جلب_ليغتكورف": "gatspy.datasets.rrlyrae.PartialRRLyraeLC.get_lightcurve",
    "جاتسبي_داتاسيتس_رليراي_بارتيال_RR_ليراي_LC_فروم_رليراي": "gatspy.datasets.rrlyrae.PartialRRLyraeLC.from_rrlyrae",
    "جاتسبي_داتاسيتس_رليراي_جينيراتيد_RR_ليراي_جينيراتيد": "gatspy.datasets.rrlyrae_generated.RRLyraeGenerated",
    "جاتسبي_داتاسيتس_رليراي_جينيراتيد_RR_ليراي_جينيراتيد_جينيراتيد": "gatspy.datasets.rrlyrae_generated.RRLyraeGenerated.generated",
    "جاتسبي_داتاسيتس_رليراي_جينيراتيد_RR_ليراي_جينيراتيد_وبسيرفيد": "gatspy.datasets.rrlyrae_generated.RRLyraeGenerated.observed",
    "جاتسبي_داتاسيتس_رليراي_فيتش_رليراي": "gatspy.datasets.rrlyrae.fetch_rrlyrae",
    "جاتسبي_داتاسيتس_رليراي_فيتش_رليراي_تيمبلاتيس": "gatspy.datasets.rrlyrae.fetch_rrlyrae_templates",
    "جاتسبي_داتاسيتس_رليراي_فيتش_رليراي_فيتداتا": "gatspy.datasets.rrlyrae.fetch_rrlyrae_fitdata",
    "جاتسبي_داتاسيتس_رليراي_فيتش_رليراي_لك_بارامس": "gatspy.datasets.rrlyrae.fetch_rrlyrae_lc_params",
    "جاتسبي_سيتوب": "gatspy.setup",
}

GATSPY_CONSTS = {
    "جاتسبي_داتاسيتس_رليراي_SESAR_رليراي_URL": "gatspy.datasets.rrlyrae.SESAR_RRLYRAE_URL",
}

IMPORT_MODULES = ['gatspy', 'gatspy.datasets.rrlyrae', 'gatspy.datasets.rrlyrae_generated', 'gatspy.periodic.lomb_scargle', 'gatspy.periodic.lomb_scargle_fast', 'gatspy.periodic.lomb_scargle_multiband', 'gatspy.periodic.modeler', 'gatspy.periodic.naive_multiband', 'gatspy.periodic.optimizer', 'gatspy.periodic.supersmoother', 'gatspy.periodic.template_modeler', 'gatspy.periodic.trended_lomb_scargle']
IMPORT_CHECK = r"(?<![\w.])(?:gatspy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GATSPY_HELP = [
    "# gatspy - مكتبة gatspy للغة APL",
]

_GATSPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gatspy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GATSPY_CONSTS:
        return GATSPY_CONSTS[word]
    if word in GATSPY_FUNCS:
        return GATSPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GATSPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GATSPY_TOKEN.sub(_gatspy_replace, text)
