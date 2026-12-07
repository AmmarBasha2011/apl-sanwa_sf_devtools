"""مولّد تلقائياً — مكتبة sanwa_sf_devtools لـ APL.

مكتبة sf_devtools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sf_devtools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SANWA_SF_DEVTOOLS_FUNCS = {
    "سف_ديفتولس_كور_ساليسفورك_ساليسفورك_كلي": "sf_devtools.core.salesforce.SalesforceCli",
    "سف_ديفتولس_كور_ساليسفورك_ساليسفورك_كلي_جلب_باكاج_فيرسيونس": "sf_devtools.core.salesforce.SalesforceCli.get_package_versions",
    "سف_ديفتولس_كور_ساليسفورك_ساليسفورك_كلي_خطأ": "sf_devtools.core.salesforce.SalesforceCliError",
    "سف_ديفتولس_كور_ساليسفورك_ساليسفورك_كلي_ديسبلي_ورجس_تابل": "sf_devtools.core.salesforce.SalesforceCli.display_orgs_table",
    "سف_ديفتولس_كور_ساليسفورك_ساليسفورك_كلي_شغّل_كوماند": "sf_devtools.core.salesforce.SalesforceCli.run_command",
    "سف_ديفتولس_كور_ساليسفورك_ساليسفورك_كلي_قائمة_ورجس": "sf_devtools.core.salesforce.SalesforceCli.list_orgs",
    "سف_ديفتولس_كور_كومون_إعداد": "sf_devtools.core.common.Config",
    "سف_ديفتولس_كور_كومون_إنشاء_باسيك_سفدكس_بروجيكت": "sf_devtools.core.common.create_basic_sfdx_project",
    "سف_ديفتولس_كور_كومون_تشيك_بريريكويسيتيس": "sf_devtools.core.common.check_prerequisites",
    "سف_ديفتولس_كور_كومون_تشيك_دري_شغّل": "sf_devtools.core.common.check_dry_run",
    "سف_ديفتولس_كور_كومون_ساليسفورك_كلي": "sf_devtools.core.common.SalesforceCli",
    "سف_ديفتولس_كور_كومون_ساليسفورك_كلي_الياس_إلى_وسيرنام": "sf_devtools.core.common.SalesforceCli.alias_to_username",
    "سف_ديفتولس_كور_كومون_ساليسفورك_كلي_جلب_سكراتش_ورجس": "sf_devtools.core.common.SalesforceCli.get_scratch_orgs",
    "سف_ديفتولس_كور_كومون_ساليسفورك_كلي_جلب_كل_ورجس": "sf_devtools.core.common.SalesforceCli.get_all_orgs",
    "سف_ديفتولس_كور_كومون_ساليسفورك_كلي_جلب_ورجس": "sf_devtools.core.common.SalesforceCli.get_orgs",
    "سف_ديفتولس_كور_كومون_ساليسفورك_كلي_حمّل_ورج_ذاكرة_مؤقتة": "sf_devtools.core.common.SalesforceCli.load_org_cache",
    "سف_ديفتولس_كور_كومون_ساليسفورك_كلي_خطأ": "sf_devtools.core.common.SalesforceCliError",
    "سف_ديفتولس_كور_كومون_ساليسفورك_كلي_شغّل_كوماند": "sf_devtools.core.common.SalesforceCli.run_command",
    "سف_ديفتولس_كور_كومون_سجل_خطأ": "sf_devtools.core.common.log_error",
    "سف_ديفتولس_كور_كومون_سجل_ستيب": "sf_devtools.core.common.log_step",
    "سف_ديفتولس_كور_كومون_سجل_سوكسيس": "sf_devtools.core.common.log_success",
    "سف_ديفتولس_كور_كومون_سجل_معلومات": "sf_devtools.core.common.log_info",
    "سف_ديفتولس_كور_كومون_سجل_وارن": "sf_devtools.core.common.log_warn",
    "سف_ديفتولس_كور_كومون_لوجير": "sf_devtools.core.common.Logger",
    "سف_ديفتولس_كور_كومون_لوجير_خطأ": "sf_devtools.core.common.Logger.error",
    "سف_ديفتولس_كور_كومون_لوجير_ستيب": "sf_devtools.core.common.Logger.step",
    "سف_ديفتولس_كور_كومون_لوجير_سوكسيس": "sf_devtools.core.common.Logger.success",
    "سف_ديفتولس_كور_كومون_لوجير_معلومات": "sf_devtools.core.common.Logger.info",
    "سف_ديفتولس_كور_كومون_لوجير_وارن": "sf_devtools.core.common.Logger.warn",
    "سف_ديفتولس_كور_كومون_وسير_ينتيرفاك": "sf_devtools.core.common.UserInterface",
    "سف_ديفتولس_كور_كومون_وسير_ينتيرفاك_جلب_وسير_ينبوت": "sf_devtools.core.common.UserInterface.get_user_input",
    "سف_ديفتولس_كور_كومون_وسير_ينتيرفاك_سيليكت_فروم_مينو": "sf_devtools.core.common.UserInterface.select_from_menu",
    "سف_ديفتولس_كور_كومون_وسير_ينتيرفاك_سيليكت_ورج": "sf_devtools.core.common.UserInterface.select_org",
    "سف_ديفتولس_كور_كومون_وسير_ينتيرفاك_كونفيرم": "sf_devtools.core.common.UserInterface.confirm",
    "سف_ديفتولس_مودوليس_إعداد_إعداد_ماناجير": "sf_devtools.modules.config.ConfigManager",
    "سف_ديفتولس_مودوليس_إعداد_إعداد_ماناجير_شو_مينو": "sf_devtools.modules.config.ConfigManager.show_menu",
    "سف_ديفتولس_مودوليس_باكاج_ديبلوي_باكاج_ديبلوي_ماناجير": "sf_devtools.modules.package_deploy.PackageDeployManager",
    "سف_ديفتولس_مودوليس_باكاج_ديبلوي_باكاج_ديبلوي_ماناجير_شو_مينو": "sf_devtools.modules.package_deploy.PackageDeployManager.show_menu",
    "سف_ديفتولس_مودوليس_باكاج_سيرفيك_باكاج_سيرفيك": "sf_devtools.modules.package_service.PackageService",
    "سف_ديفتولس_مودوليس_باكاج_سيرفيك_باكاج_سيرفيك_إنشاء_باكاج": "sf_devtools.modules.package_service.PackageService.create_package",
    "سف_ديفتولس_مودوليس_باكاج_سيرفيك_باكاج_سيرفيك_إنشاء_باكاج_فيرسيون": "sf_devtools.modules.package_service.PackageService.create_package_version",
    "سف_ديفتولس_مودوليس_باكاج_سيرفيك_باكاج_سيرفيك_احذف_باكاج": "sf_devtools.modules.package_service.PackageService.delete_package",
    "سف_ديفتولس_مودوليس_باكاج_سيرفيك_باكاج_سيرفيك_احذف_باكاج_فيرسيون": "sf_devtools.modules.package_service.PackageService.delete_package_version",
    "سف_ديفتولس_مودوليس_باكاج_سيرفيك_باكاج_سيرفيك_ديبلوي_دري_شغّل_حسب_ساورك_دير": "sf_devtools.modules.package_service.PackageService.deploy_dry_run_by_source_dir",
    "سف_ديفتولس_مودوليس_باكاج_سيرفيك_باكاج_سيرفيك_ديبلوي_دري_شغّل_حسب_مانيفيست": "sf_devtools.modules.package_service.PackageService.deploy_dry_run_by_manifest",
    "سف_ديفتولس_مودوليس_باكاج_سيرفيك_باكاج_سيرفيك_ريتريف_كونفيرت_تزامن": "sf_devtools.modules.package_service.PackageService.retrieve_convert_sync",
    "سف_ديفتولس_مودوليس_باكاج_سيرفيك_باكاج_سيرفيك_فورمات_ويث_بريتير": "sf_devtools.modules.package_service.PackageService.format_with_prettier",
    "سف_ديفتولس_مودوليس_باكاج_سيرفيك_باكاج_سيرفيك_قائمة_باكاج_فيرسيونس": "sf_devtools.modules.package_service.PackageService.list_package_versions",
    "سف_ديفتولس_مودوليس_باكاج_سيرفيك_باكاج_سيرفيك_قائمة_باكاجيس": "sf_devtools.modules.package_service.PackageService.list_packages",
    "سف_ديفتولس_مودوليس_باكاج_سيرفيك_باكاج_سيرفيك_ينسور_ديفهوب": "sf_devtools.modules.package_service.PackageService.ensure_devhub",
    "سف_ديفتولس_مودوليس_سفدمو_تزامن_سفدمو_تزامن_ماناجير": "sf_devtools.modules.sfdmu_sync.SfdmuSyncManager",
    "سف_ديفتولس_مودوليس_سفدمو_تزامن_سفدمو_تزامن_ماناجير_شو_مينو": "sf_devtools.modules.sfdmu_sync.SfdmuSyncManager.show_menu",
    "سف_ديفتولس_مودوليس_سكراتش_ورج_سكراتش_ورج_ماناجير": "sf_devtools.modules.scratch_org.ScratchOrgManager",
    "سف_ديفتولس_مودوليس_سكراتش_ورج_سكراتش_ورج_ماناجير_إنشاء_سكراتش_ورج": "sf_devtools.modules.scratch_org.ScratchOrgManager.create_scratch_org",
    "سف_ديفتولس_مودوليس_سكراتش_ورج_سكراتش_ورج_ماناجير_احذف_سكراتش_ورج": "sf_devtools.modules.scratch_org.ScratchOrgManager.delete_scratch_org",
    "سف_ديفتولس_مودوليس_سكراتش_ورج_سكراتش_ورج_ماناجير_افتح_سكراتش_ورج": "sf_devtools.modules.scratch_org.ScratchOrgManager.open_scratch_org",
    "سف_ديفتولس_مودوليس_سكراتش_ورج_سكراتش_ورج_ماناجير_بولك_احذف_سكراتش_ورجس": "sf_devtools.modules.scratch_org.ScratchOrgManager.bulk_delete_scratch_orgs",
    "سف_ديفتولس_مودوليس_سكراتش_ورج_سكراتش_ورج_ماناجير_شو_سكراتش_ورج_معلومات": "sf_devtools.modules.scratch_org.ScratchOrgManager.show_scratch_org_info",
    "سف_ديفتولس_مودوليس_سكراتش_ورج_سكراتش_ورج_ماناجير_شو_مينو": "sf_devtools.modules.scratch_org.ScratchOrgManager.show_menu",
    "سف_ديفتولس_مودوليس_سكراتش_ورج_سكراتش_ورج_ماناجير_قائمة_سكراتش_ورجس": "sf_devtools.modules.scratch_org.ScratchOrgManager.list_scratch_orgs",
    "سف_ديفتولس_مودوليس_سكراتش_ورج_سكراتش_ورج_ماناجير_ورج_شاب_مينو": "sf_devtools.modules.scratch_org.ScratchOrgManager.org_shape_menu",
    "سف_ديفتولس_مودوليس_كور_باكاج_كور_باكاج_ماناجير": "sf_devtools.modules.core_package.CorePackageManager",
    "سف_ديفتولس_مودوليس_كور_باكاج_كور_باكاج_ماناجير_إنشاء_كور_باكاج": "sf_devtools.modules.core_package.CorePackageManager.create_core_package",
    "سف_ديفتولس_مودوليس_كور_باكاج_كور_باكاج_ماناجير_إنشاء_كور_باكاج_فيرسيون": "sf_devtools.modules.core_package.CorePackageManager.create_core_package_version",
    "سف_ديفتولس_مودوليس_كور_باكاج_كور_باكاج_ماناجير_حدّث_كور_ميتاداتا": "sf_devtools.modules.core_package.CorePackageManager.update_core_metadata",
    "سف_ديفتولس_مودوليس_كور_باكاج_كور_باكاج_ماناجير_ديبلوي_كور_دري_شغّل": "sf_devtools.modules.core_package.CorePackageManager.deploy_core_dry_run",
    "سف_ديفتولس_مودوليس_كور_باكاج_كور_باكاج_ماناجير_شو_مينو": "sf_devtools.modules.core_package.CorePackageManager.show_menu",
    "سف_ديفتولس_مودوليس_كور_باكاج_كور_باكاج_ماناجير_قائمة_كور_باكاجيس": "sf_devtools.modules.core_package.CorePackageManager.list_core_packages",
    "سف_ديفتولس_مودوليس_مانيفيست_ماناجير_مانيفيست_ماناجير": "sf_devtools.modules.manifest_manager.ManifestManager",
    "سف_ديفتولس_مودوليس_مانيفيست_ماناجير_مانيفيست_ماناجير_شو_مينو": "sf_devtools.modules.manifest_manager.ManifestManager.show_menu",
    "سف_ديفتولس_مودوليس_ميس_باكاج_ميس_باكاج_ماناجير": "sf_devtools.modules.mes_package.MesPackageManager",
    "سف_ديفتولس_مودوليس_ميس_باكاج_ميس_باكاج_ماناجير_شو_مينو": "sf_devtools.modules.mes_package.MesPackageManager.show_menu",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_جيت_وبس_جيت_اكتيون_نتيجة": "sf_devtools.modules.main_project.git_ops.GitActionResult",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_جيت_وبس_جيت_وبس": "sf_devtools.modules.main_project.git_ops.GitOps",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_جيت_وبس_جيت_وبس_إنشاء_فيتور_برانتش": "sf_devtools.modules.main_project.git_ops.GitOps.create_feature_branch",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_جيت_وبس_جيت_وبس_إنشاء_مانوال_تاج": "sf_devtools.modules.main_project.git_ops.GitOps.create_manual_tag",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_جيت_وبس_جيت_وبس_برينت_ستاتوس_شورت": "sf_devtools.modules.main_project.git_ops.GitOps.print_status_short",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_جيت_وبس_جيت_وبس_بوش_كورينت_برانتش": "sf_devtools.modules.main_project.git_ops.GitOps.push_current_branch",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_جيت_وبس_جيت_وبس_ريباس_ونتو_مين": "sf_devtools.modules.main_project.git_ops.GitOps.rebase_onto_main",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_جيت_وبس_جيت_وبس_ستاج_اند_كوميت": "sf_devtools.modules.main_project.git_ops.GitOps.stage_and_commit",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_ريتريف_وبس_ريتريف_وبس": "sf_devtools.modules.main_project.retrieve_ops.RetrieveOps",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_ريتريف_وبس_ريتريف_وبس_ريتريف_اند_يكسباند": "sf_devtools.modules.main_project.retrieve_ops.RetrieveOps.retrieve_and_expand",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_كونفيرت_ديبلوي_وبس_كونفيرت_ديبلوي_وبس": "sf_devtools.modules.main_project.convert_deploy_ops.ConvertDeployOps",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_كونفيرت_ديبلوي_وبس_كونفيرت_ديبلوي_وبس_ديبلوي": "sf_devtools.modules.main_project.convert_deploy_ops.ConvertDeployOps.deploy",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_كونفيرت_ديبلوي_وبس_كونفيرت_ديبلوي_وبس_كونفيرت_ساورك": "sf_devtools.modules.main_project.convert_deploy_ops.ConvertDeployOps.convert_source",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_مانيفيست_وبس_مانيفيست_وبس": "sf_devtools.modules.main_project.manifest_ops.ManifestOps",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_مانيفيست_وبس_مانيفيست_وبس_جينيرات_مانيفيست": "sf_devtools.modules.main_project.manifest_ops.ManifestOps.generate_manifest",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_ورج_إعداد_ورج_إعداد": "sf_devtools.modules.main_project.org_config.OrgConfig",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_ورج_إعداد_ورج_إعداد_بيانات": "sf_devtools.modules.main_project.org_config.OrgConfigData",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_ورج_إعداد_ورج_إعداد_حمّل": "sf_devtools.modules.main_project.org_config.OrgConfig.load",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_ورج_إعداد_ورج_إعداد_ساف": "sf_devtools.modules.main_project.org_config.OrgConfig.save",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_ورج_إعداد_ورج_إعداد_ميجرات_فروم_ليجاسي": "sf_devtools.modules.main_project.org_config.OrgConfig.migrate_from_legacy",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_ورج_إعداد_ورج_إعداد_ينسور": "sf_devtools.modules.main_project.org_config.OrgConfig.ensure",
    "سف_ديفتولس_مين_إعداد_شو": "sf_devtools.main.config_show",
    "سف_ديفتولس_مين_إعداد_ينيت": "sf_devtools.main.config_init",
    "سف_ديفتولس_مين_فيرسيون_رد_نداء": "sf_devtools.main.version_callback",
    "سف_ديفتولس_مين_مين": "sf_devtools.main.main",
    "سف_ديفتولس_وي_جيت_مينو_جيت_سوبورت_UI": "sf_devtools.ui.git_menu.GitSupportUI",
    "سف_ديفتولس_وي_جيت_مينو_جيت_سوبورت_UI_شو_مينو": "sf_devtools.ui.git_menu.GitSupportUI.show_menu",
    "سف_ديفتولس_وي_سانوا_مين_برودوكتيون_باكوب_UI": "sf_devtools.ui.sanwa_main.ProductionBackupUI",
    "سف_ديفتولس_وي_سانوا_مين_برودوكتيون_باكوب_UI_شو_مينو": "sf_devtools.ui.sanwa_main.ProductionBackupUI.show_menu",
    "سف_ديفتولس_وي_سانوا_مين_سانوا_مين_UI": "sf_devtools.ui.sanwa_main.SanwaMainUI",
    "سف_ديفتولس_وي_سانوا_مين_سانوا_مين_UI_شو_مينو": "sf_devtools.ui.sanwa_main.SanwaMainUI.show_menu",
    "سف_ديفتولس_وي_ميس_مينو_ميس_مينو_UI": "sf_devtools.ui.mes_menu.MesMenuUI",
    "سف_ديفتولس_وي_ميس_مينو_ميس_مينو_UI_شو_مينو": "sf_devtools.ui.mes_menu.MesMenuUI.show_menu",
    "سف_ديفتولس_وي_هيلب_عروض_شو_فيرسيون": "sf_devtools.ui.help_views.show_version",
    "سف_ديفتولس_وي_هيلب_عروض_شو_هيلب": "sf_devtools.ui.help_views.show_help",
    "سف_ديفتولس_وي_ينتيراكتيف_ينتيراكتيف_UI": "sf_devtools.ui.interactive.InteractiveUI",
    "سف_ديفتولس_وي_ينتيراكتيف_ينتيراكتيف_UI_شغّل": "sf_devtools.ui.interactive.InteractiveUI.run",
    "سف_ديفتولس_وي_ينتيراكتيف_ينتيراكتيف_UI_شو_بانير": "sf_devtools.ui.interactive.InteractiveUI.show_banner",
    "سف_ديفتولس_وي_ينتيراكتيف_ينتيراكتيف_UI_شو_مين_مينو": "sf_devtools.ui.interactive.InteractiveUI.show_main_menu",
}

SANWA_SF_DEVTOOLS_CONSTS = {
    "سف_ديفتولس_مودوليس_مين_بروجيكت_ورج_إعداد_ORG_TOML_FILE": "sf_devtools.modules.main_project.org_config.ORG_TOML_FILE",
    "سف_ديفتولس_مودوليس_مين_بروجيكت_ورج_إعداد_ليجاسي_JSON_FILE": "sf_devtools.modules.main_project.org_config.LEGACY_JSON_FILE",
}

IMPORT_MODULES = ['sf_devtools', 'sf_devtools.core.common', 'sf_devtools.core.salesforce', 'sf_devtools.main', 'sf_devtools.modules.config', 'sf_devtools.modules.core_package', 'sf_devtools.modules.main_project.convert_deploy_ops', 'sf_devtools.modules.main_project.git_ops', 'sf_devtools.modules.main_project.manifest_ops', 'sf_devtools.modules.main_project.org_config', 'sf_devtools.modules.main_project.retrieve_ops', 'sf_devtools.modules.manifest_manager', 'sf_devtools.modules.mes_package', 'sf_devtools.modules.package_deploy', 'sf_devtools.modules.package_service', 'sf_devtools.modules.scratch_org', 'sf_devtools.modules.sfdmu_sync', 'sf_devtools.ui.git_menu', 'sf_devtools.ui.help_views', 'sf_devtools.ui.interactive', 'sf_devtools.ui.mes_menu', 'sf_devtools.ui.sanwa_main']
IMPORT_CHECK = r"(?<![\w.])(?:sf_devtools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SANWA_SF_DEVTOOLS_HELP = [
    "# sanwa_sf_devtools - مكتبة sf_devtools للغة APL",
]

_SANWA_SF_DEVTOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sanwa_sf_devtools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SANWA_SF_DEVTOOLS_CONSTS:
        return SANWA_SF_DEVTOOLS_CONSTS[word]
    if word in SANWA_SF_DEVTOOLS_FUNCS:
        return SANWA_SF_DEVTOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SANWA_SF_DEVTOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SANWA_SF_DEVTOOLS_TOKEN.sub(_sanwa_sf_devtools_replace, text)
