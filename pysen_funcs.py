"""مولّد تلقائياً — مكتبة pysen لـ APL.

مكتبة pysen للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pysen، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSEN_FUNCS = {
    "بيسين_بروسيس_وتيلس_أضف_بيثون_يكسيكوتابل": "pysen.process_utils.add_python_executable",
    "بيسين_بروسيس_وتيلس_شغّل": "pysen.process_utils.run",
    "بيسين_بلاك_بلاك": "pysen.black.Black",
    "بيسين_بلاك_بلاك_إنشاء_كوماند": "pysen.black.Black.create_command",
    "بيسين_بلاك_بلاك_كوماند": "pysen.black.BlackCommand",
    "بيسين_بلاك_بلاك_كوماند_شغّل_فيليس": "pysen.black.BlackCommand.run_files",
    "بيسين_بلاك_بلاك_يكسبورت_سيتينجس": "pysen.black.Black.export_settings",
    "بيسين_بلوجين_بلوجين_أساس": "pysen.plugin.PluginBase",
    "بيسين_بلوجين_بلوجين_أساس_حمّل": "pysen.plugin.PluginBase.load",
    "بيسين_بلوجين_لودير_حمّل_بلوجين": "pysen.plugin_loader.load_plugin",
    "بيسين_بلوجين_لودير_حمّل_فروم_ملف": "pysen.plugin_loader.load_from_file",
    "بيسين_بلوجين_لودير_حمّل_فروم_مودول": "pysen.plugin_loader.load_from_module",
    "بيسين_بي_فيرسيون_بيثون_فيرسيون": "pysen.py_version.PythonVersion",
    "بيسين_بي_فيرسيون_بيثون_فيرسيون_بارس_شورت_ريبريسينتاتيون": "pysen.py_version.PythonVersion.parse_short_representation",
    "بيسين_بي_فيرسيون_فيرسيون_ريبريسينتاتيون": "pysen.py_version.VersionRepresentation",
    "بيسين_بي_فيرسيون_فيرسيون_ريبريسينتاتيون_فروم_نص": "pysen.py_version.VersionRepresentation.from_str",
    "بيسين_بي_فيرسيون_فيرسيون_ريبريسينتاتيون_هل_كومباتيبل": "pysen.py_version.VersionRepresentation.is_compatible",
    "بيسين_بي_مودول_حمّل": "pysen.py_module.load",
    "بيسين_بيبروجيكت_جد_إعداد": "pysen.pyproject.find_config",
    "بيسين_بيبروجيكت_جد_إعداد_ريكورسيف": "pysen.pyproject.find_config_recursive",
    "بيسين_بيبروجيكت_جد_بيبروجيكت": "pysen.pyproject.find_pyproject",
    "بيسين_بيبروجيكت_حمّل_لينت_كومبونينتس": "pysen.pyproject.load_lint_components",
    "بيسين_بيبروجيكت_حمّل_مانيفيست": "pysen.pyproject.load_manifest",
    "بيسين_بيبروجيكت_ريسولف_لينت_إعداد_ينهيريتانك": "pysen.pyproject.resolve_lint_config_inheritance",
    "بيسين_بيبروجيكت_ريسولف_ينهيريتانك": "pysen.pyproject.resolve_inheritance",
    "بيسين_بيبروجيكت_موديل_إعداد": "pysen.pyproject_model.Config",
    "بيسين_بيبروجيكت_موديل_بارس": "pysen.pyproject_model.parse",
    "بيسين_بيبروجيكت_موديل_بلوجين_إعداد": "pysen.pyproject_model.PluginConfig",
    "بيسين_بيبروجيكت_موديل_جلب_تول_سيكتيون": "pysen.pyproject_model.get_tool_section",
    "بيسين_بيبروجيكت_موديل_لينت_إعداد": "pysen.pyproject_model.LintConfig",
    "بيسين_بيبروجيكت_موديل_لينت_إعداد_حدّث": "pysen.pyproject_model.LintConfig.update",
    "بيسين_بيبروجيكت_موديل_يملك_تول_سيكتيون": "pysen.pyproject_model.has_tool_section",
    "بيسين_تسجيل_وتيلس_جلب_بروسيس_اوتبوت_لوجير": "pysen.logging_utils.get_process_output_logger",
    "بيسين_تسجيل_وتيلس_جلب_ريبورتير_لوجير": "pysen.logging_utils.get_reporter_logger",
    "بيسين_تسجيل_وتيلس_سيتوب_لوجير": "pysen.logging_utils.setup_logger",
    "بيسين_تسجيل_وتيلس_كوماند_تسجيل_خيارات": "pysen.logging_utils.CommandLoggingOptions",
    "بيسين_تسجيل_وتيلس_كوماند_تسجيل_خيارات_بدء_تسجيل": "pysen.logging_utils.CommandLoggingOptions.start_logging",
    "بيسين_جيت_وتيلس_تشيك_تراكيد": "pysen.git_utils.check_tracked",
    "بيسين_جيت_وتيلس_تشيك_جيت_افيلابل": "pysen.git_utils.check_git_available",
    "بيسين_جيت_وتيلس_جيت_ريبوسيتوري_نوت_فاوند_خطأ": "pysen.git_utils.GitRepositoryNotFoundError",
    "بيسين_خطأ_أسطر_بارس_خطأ_أسطر": "pysen.error_lines.parse_error_lines",
    "بيسين_خطأ_أسطر_بارس_خطأ_ديفس": "pysen.error_lines.parse_error_diffs",
    "بيسين_دومبير_فرّغ": "pysen.dumper.dump",
    "بيسين_دومبير_فرّغ_تومل": "pysen.dumper.dump_toml",
    "بيسين_دومبير_فرّغ_كفج": "pysen.dumper.dump_cfg",
    "بيسين_دياجنوستيك_دياجنوستيك": "pysen.diagnostic.Diagnostic",
    "بيسين_دياجنوستيك_دياجنوستيك_فورماتير": "pysen.diagnostic.DiagnosticFormatter",
    "بيسين_دياجنوستيك_دياجنوستيك_فورماتير_فورمات": "pysen.diagnostic.DiagnosticFormatter.format",
    "بيسين_ديست_فيرسيون_جلب_فيرسيون": "pysen.dist_version.get_version",
    "بيسين_رونير_خيارات_شغّل_خيارات": "pysen.runner_options.RunOptions",
    "بيسين_رونير_خيارات_مسار_كونتيكست": "pysen.runner_options.PathContext",
    "بيسين_رونير_رونير": "pysen.runner.Runner",
    "بيسين_رونير_رونير_بارس_مانيفيست_ارجومينتس": "pysen.runner.Runner.parse_manifest_arguments",
    "بيسين_رونير_رونير_جلب_تارجيتس": "pysen.runner.Runner.get_targets",
    "بيسين_رونير_رونير_سيتوب_مانيفيست_ارجبارس": "pysen.runner.Runner.setup_manifest_argparse",
    "بيسين_رونير_رونير_شغّل": "pysen.runner.Runner.run",
    "بيسين_رونير_رونير_يكسبورت_سيتينجس": "pysen.runner.Runner.export_settings",
    "بيسين_رونير_شغّل_تارجيت": "pysen.runner.run_target",
    "بيسين_ريبورتير_ريبورتير": "pysen.reporter.Reporter",
    "بيسين_ريبورتير_ريبورتير_ريبورت_دياجنوستيكس": "pysen.reporter.Reporter.report_diagnostics",
    "بيسين_ريبورتير_ريبورتير_ريبورت_كوماند": "pysen.reporter.Reporter.report_command",
    "بيسين_ريبورتير_ريبورتير_ضبط_نتيجة": "pysen.reporter.Reporter.set_result",
    "بيسين_ريبورتير_ريبورتير_فاكتوري": "pysen.reporter.ReporterFactory",
    "بيسين_ريبورتير_ريبورتير_فاكتوري_إنشاء": "pysen.reporter.ReporterFactory.create",
    "بيسين_ريبورتير_ريبورتير_فاكتوري_تسجيل_هاندليرس": "pysen.reporter.ReporterFactory.logging_handlers",
    "بيسين_ريبورتير_ريبورتير_فاكتوري_فورمات_خطأ_سوماري": "pysen.reporter.ReporterFactory.format_error_summary",
    "بيسين_ريبورتير_ريبورتير_فاكتوري_فورمات_دياجنوستيك_سوماري": "pysen.reporter.ReporterFactory.format_diagnostic_summary",
    "بيسين_ريبورتير_ريبورتير_فاكتوري_فورمات_سوماري": "pysen.reporter.ReporterFactory.format_summary",
    "بيسين_ريبورتير_ريبورتير_فاكتوري_يملك_خطأ": "pysen.reporter.ReporterFactory.has_error",
    "بيسين_ساورك_ساورك": "pysen.source.Source",
    "بيسين_ساورك_ساورك_أضف_استثناء": "pysen.source.Source.add_exclude",
    "بيسين_ساورك_ساورك_أضف_تضمين": "pysen.source.Source.add_include",
    "بيسين_ساورك_ساورك_احذف_استثناء": "pysen.source.Source.remove_exclude",
    "بيسين_ساورك_ساورك_احذف_تضمين": "pysen.source.Source.remove_include",
    "بيسين_ساورك_ساورك_انسخ": "pysen.source.Source.copy",
    "بيسين_ساورك_ساورك_تكرار_استثناء_ينتريس": "pysen.source.Source.iter_exclude_entries",
    "بيسين_ساورك_ساورك_تكرار_تضمين_ينتريس": "pysen.source.Source.iter_include_entries",
    "بيسين_ساورك_ساورك_ريسولف_فيليس": "pysen.source.Source.resolve_files",
    "بيسين_ساورك_ساورك_ينتري_سيتينج": "pysen.source.SourceEntrySetting",
    "بيسين_ساورك_يكستينسيون_صفّي": "pysen.source.extension_filter",
    "بيسين_سيتينج_إلى_داش_كاس": "pysen.setting.to_dash_case",
    "بيسين_سيتينج_سيتينج_أساس": "pysen.setting.SettingBase",
    "بيسين_سيتينج_سيتينج_أساس_اسديكت": "pysen.setting.SettingBase.asdict",
    "بيسين_سيتينج_سيتينج_ملف": "pysen.setting.SettingFile",
    "بيسين_سيتينج_سيتينج_ملف_اس_قاموس": "pysen.setting.SettingFile.as_dict",
    "بيسين_سيتينج_سيتينج_ملف_جلب_سيكتيون": "pysen.setting.SettingFile.get_section",
    "بيسين_سيتينج_سيتينج_ملف_حدّث_حسب_ينتري": "pysen.setting.SettingFile.update_by_entry",
    "بيسين_سيتينج_سيتينج_ملف_ضبط_سيكتيون": "pysen.setting.SettingFile.set_section",
    "بيسين_سيتينج_سيتينج_ملف_ينتريس": "pysen.setting.SettingFile.entries",
    "بيسين_شغّل": "pysen.run",
    "بيسين_فاكتوري_كونفيجور_لينت": "pysen.factory.configure_lint",
    "بيسين_فاكتوري_كونفيجور_لينت_خيارات": "pysen.factory.ConfigureLintOptions",
    "بيسين_فاكتوري_ميبي_مودول_خيار": "pysen.factory.MypyModuleOption",
    "بيسين_فاكتوري_ميبي_مودول_خيار_جلب_سيتينج": "pysen.factory.MypyModuleOption.get_setting",
    "بيسين_فلاك_8_فلاك_8": "pysen.flake8.Flake8",
    "بيسين_فلاك_8_فلاك_8_إنشاء_كوماند": "pysen.flake8.Flake8.create_command",
    "بيسين_فلاك_8_فلاك_8_كوماند": "pysen.flake8.Flake8Command",
    "بيسين_فلاك_8_فلاك_8_كوماند_شغّل_فيليس": "pysen.flake8.Flake8Command.run_files",
    "بيسين_فلاك_8_فلاك_8_يكسبورت_سيتينجس": "pysen.flake8.Flake8.export_settings",
    "بيسين_كلي_إعداد_بارس": "pysen.cli_config.parse",
    "بيسين_كلي_إعداد_كلي_إعداد": "pysen.cli_config.CliConfig",
    "بيسين_كلي_بروسيس_اوتبوت_نمط": "pysen.cli.ProcessOutputMode",
    "بيسين_كلي_سجل_ليفيل": "pysen.cli.LogLevel",
    "بيسين_كلي_كلي": "pysen.cli.cli",
    "بيسين_كوماند_تشيك_كوماند_ينستاليد": "pysen.command.check_command_installed",
    "بيسين_كوماند_كوماند_أساس": "pysen.command.CommandBase",
    "بيسين_كوماند_كوماند_أساس_شغّل": "pysen.command.CommandBase.run",
    "بيسين_كوماند_كوماند_أساس_شغّل_فيليس": "pysen.command.CommandBase.run_files",
    "بيسين_كومبونينت_كومبونينت_أساس": "pysen.component.ComponentBase",
    "بيسين_كومبونينت_كومبونينت_أساس_إنشاء_كوماند": "pysen.component.ComponentBase.create_command",
    "بيسين_كومبونينت_كومبونينت_أساس_يكسبورت_سيتينجس": "pysen.component.ComponentBase.export_settings",
    "بيسين_كومبونينت_لينت_كومبونينت_أساس": "pysen.component.LintComponentBase",
    "بيسين_لينت_كوماند_سينجل_ملف_فورمات_كوماند_أساس": "pysen.lint_command.SingleFileFormatCommandBase",
    "بيسين_لينت_كوماند_سينجل_ملف_فورمات_كوماند_أساس_تشيك": "pysen.lint_command.SingleFileFormatCommandBase.check",
    "بيسين_لينت_كوماند_سينجل_ملف_فورمات_كوماند_أساس_فورمات": "pysen.lint_command.SingleFileFormatCommandBase.format",
    "بيسين_لينت_كوماند_سينجل_ملف_لينت_كوماند_أساس": "pysen.lint_command.SingleFileLintCommandBase",
    "بيسين_لينت_كوماند_سينجل_ملف_لينت_كوماند_أساس_تشيك": "pysen.lint_command.SingleFileLintCommandBase.check",
    "بيسين_لينت_كوماند_سينجل_ملف_لينت_كوماند_أساس_شغّل_فيليس": "pysen.lint_command.SingleFileLintCommandBase.run_files",
    "بيسين_لينت_كوماند_سينجل_ملف_لينت_كوماند_أساس_صفّي": "pysen.lint_command.SingleFileLintCommandBase.filter",
    "بيسين_لينت_كوماند_لينت_كوماند_أساس": "pysen.lint_command.LintCommandBase",
    "بيسين_لينت_كوماند_لينت_كوماند_أساس_جيت_ينابليد": "pysen.lint_command.LintCommandBase.git_enabled",
    "بيسين_مانيفيست_بويلدير_بويلد": "pysen.manifest_builder.build",
    "بيسين_مانيفيست_جلب_تارجيت": "pysen.manifest.get_target",
    "بيسين_مانيفيست_جلب_تارجيتس": "pysen.manifest.get_targets",
    "بيسين_مانيفيست_مانيفيست": "pysen.manifest.Manifest",
    "بيسين_مانيفيست_مانيفيست_أساس": "pysen.manifest.ManifestBase",
    "بيسين_مانيفيست_مانيفيست_أساس_جلب_تارجيت": "pysen.manifest.ManifestBase.get_target",
    "بيسين_مانيفيست_مانيفيست_أساس_جلب_تارجيتس": "pysen.manifest.ManifestBase.get_targets",
    "بيسين_مانيفيست_مانيفيست_أساس_كونفيجور_بارسير": "pysen.manifest.ManifestBase.configure_parser",
    "بيسين_مانيفيست_مانيفيست_أساس_يكسبورت_سيتينجس": "pysen.manifest.ManifestBase.export_settings",
    "بيسين_مانيفيست_مانيفيست_جلب_تارجيت": "pysen.manifest.Manifest.get_target",
    "بيسين_مانيفيست_مانيفيست_جلب_تارجيتس": "pysen.manifest.Manifest.get_targets",
    "بيسين_مانيفيست_مانيفيست_جلب_كومبونينت": "pysen.manifest.Manifest.get_component",
    "بيسين_مانيفيست_مانيفيست_خيارات": "pysen.manifest.ManifestOptions",
    "بيسين_مانيفيست_مانيفيست_خيارات_فروم_بارسيد_ارجومينتس": "pysen.manifest.ManifestOptions.from_parsed_arguments",
    "بيسين_مانيفيست_مانيفيست_خيارات_كونفيجور_بارسير": "pysen.manifest.ManifestOptions.configure_parser",
    "بيسين_مانيفيست_مانيفيست_كونفيجور_بارسير": "pysen.manifest.Manifest.configure_parser",
    "بيسين_مانيفيست_مانيفيست_يكسبورت_سيتينجس": "pysen.manifest.Manifest.export_settings",
    "بيسين_مانيفيست_يكسبورت_سيتينجس": "pysen.manifest.export_settings",
    "بيسين_مسار_تشانج_دير": "pysen.path.change_dir",
    "بيسين_مسار_جلب_ريلاتيف_مسار": "pysen.path.get_relative_path",
    "بيسين_مسار_ريسولف_مسار": "pysen.path.resolve_path",
    "بيسين_مسار_هل_كوفيريد": "pysen.path.is_covered",
    "بيسين_مسار_هل_كونتينيد": "pysen.path.is_contained",
    "بيسين_مسار_وراب_مسار": "pysen.path.wrap_path",
    "بيسين_ميبي_ميبي": "pysen.mypy.Mypy",
    "بيسين_ميبي_ميبي_إنشاء_كوماند": "pysen.mypy.Mypy.create_command",
    "بيسين_ميبي_ميبي_بريسيت": "pysen.mypy.MypyPreset",
    "بيسين_ميبي_ميبي_بريسيت_جلب_سيتينج": "pysen.mypy.MypyPreset.get_setting",
    "بيسين_ميبي_ميبي_كوماند": "pysen.mypy.MypyCommand",
    "بيسين_ميبي_ميبي_كوماند_شغّل_فيليس": "pysen.mypy.MypyCommand.run_files",
    "بيسين_ميبي_ميبي_يكسبورت_سيتينجس": "pysen.mypy.Mypy.export_settings",
    "بيسين_يسورت_يسورت": "pysen.isort.Isort",
    "بيسين_يسورت_يسورت_إنشاء_كوماند": "pysen.isort.Isort.create_command",
    "بيسين_يسورت_يسورت_كوماند": "pysen.isort.IsortCommand",
    "بيسين_يسورت_يسورت_كوماند_شغّل_فيليس": "pysen.isort.IsortCommand.run_files",
    "بيسين_يسورت_يسورت_يكسبورت_سيتينجس": "pysen.isort.Isort.export_settings",
    "بيسين_يكست_بلاك_غلاف_بلاك_سيتينج": "pysen.ext.black_wrapper.BlackSetting",
    "بيسين_يكست_بلاك_غلاف_بلاك_سيتينج_افتراضي": "pysen.ext.black_wrapper.BlackSetting.default",
    "بيسين_يكست_بلاك_غلاف_بلاك_سيتينج_يكسبورت": "pysen.ext.black_wrapper.BlackSetting.export",
    "بيسين_يكست_بلاك_غلاف_شغّل": "pysen.ext.black_wrapper.run",
    "بيسين_يكست_فلاك_8_غلاف_شغّل": "pysen.ext.flake8_wrapper.run",
    "بيسين_يكست_فلاك_8_غلاف_فلاك_8_سيتينج": "pysen.ext.flake8_wrapper.Flake8Setting",
    "بيسين_يكست_فلاك_8_غلاف_فلاك_8_سيتينج_إلى_بلاك_كومباتيبل": "pysen.ext.flake8_wrapper.Flake8Setting.to_black_compatible",
    "بيسين_يكست_فلاك_8_غلاف_فلاك_8_سيتينج_افتراضي": "pysen.ext.flake8_wrapper.Flake8Setting.default",
    "بيسين_يكست_فلاك_8_غلاف_فلاك_8_سيتينج_يكسبورت": "pysen.ext.flake8_wrapper.Flake8Setting.export",
    "بيسين_يكست_ميبي_غلاف_شغّل": "pysen.ext.mypy_wrapper.run",
    "بيسين_يكست_ميبي_غلاف_ميبي_بلوجين": "pysen.ext.mypy_wrapper.MypyPlugin",
    "بيسين_يكست_ميبي_غلاف_ميبي_بلوجين_اس_إعداد": "pysen.ext.mypy_wrapper.MypyPlugin.as_config",
    "بيسين_يكست_ميبي_غلاف_ميبي_تارجيت": "pysen.ext.mypy_wrapper.MypyTarget",
    "بيسين_يكست_ميبي_غلاف_ميبي_سيتينج": "pysen.ext.mypy_wrapper.MypySetting",
    "بيسين_يكست_ميبي_غلاف_ميبي_سيتينج_صارم": "pysen.ext.mypy_wrapper.MypySetting.strict",
    "بيسين_يكست_ميبي_غلاف_ميبي_سيتينج_فيري_صارم": "pysen.ext.mypy_wrapper.MypySetting.very_strict",
    "بيسين_يكست_ميبي_غلاف_ميبي_سيتينج_يكسبورت": "pysen.ext.mypy_wrapper.MypySetting.export",
    "بيسين_يكست_ميبي_غلاف_ميبي_سيتينج_ينتري": "pysen.ext.mypy_wrapper.MypySetting.entry",
    "بيسين_يكست_ميبي_غلاف_ميبي_فولو_يمبورتس": "pysen.ext.mypy_wrapper.MypyFollowImports",
    "بيسين_يكست_يسورت_غلاف_شغّل": "pysen.ext.isort_wrapper.run",
    "بيسين_يكست_يسورت_غلاف_يسورت_سيتينج": "pysen.ext.isort_wrapper.IsortSetting",
    "بيسين_يكست_يسورت_غلاف_يسورت_سيتينج_إلى_بلاك_كومباتيبل": "pysen.ext.isort_wrapper.IsortSetting.to_black_compatible",
    "بيسين_يكست_يسورت_غلاف_يسورت_سيتينج_افتراضي": "pysen.ext.isort_wrapper.IsortSetting.default",
    "بيسين_يكست_يسورت_غلاف_يسورت_سيتينج_يكسبورت": "pysen.ext.isort_wrapper.IsortSetting.export",
    "بيسين_يكست_يسورت_غلاف_يسورت_سيكتيون_اسم": "pysen.ext.isort_wrapper.IsortSectionName",
    "بيسين_يكسيبتيونس_بيسين_خطأ": "pysen.exceptions.PysenError",
    "بيسين_يكسيبتيونس_بيسين_سيكتيون_نوت_فاوند_خطأ": "pysen.exceptions.PysenSectionNotFoundError",
    "بيسين_يكسيبتيونس_ديستريبوتيون_نوت_فاوند": "pysen.exceptions.DistributionNotFound",
    "بيسين_يكسيبتيونس_شغّل_تارجيت_ملف_نوت_سوبورتيد": "pysen.exceptions.RunTargetFileNotSupported",
    "بيسين_يكسيبتيونس_كوماند_نوت_فاوند_خطأ": "pysen.exceptions.CommandNotFoundError",
    "بيسين_يكسيبتيونس_ونيكسبيكتيد_خطأ_فورمات": "pysen.exceptions.UnexpectedErrorFormat",
    "بيسين_يكسيبتيونس_ينفاليد_بلوجين_خطأ": "pysen.exceptions.InvalidPluginError",
    "بيسين_يكسيبتيونس_ينفاليد_كوماند_اسم_خطأ": "pysen.exceptions.InvalidCommandNameError",
    "بيسين_يكسيبتيونس_ينفاليد_كومبونينت_اسم": "pysen.exceptions.InvalidComponentName",
    "بيسين_يكسيبتيونس_ينفاليد_كونفيجوراتيون_خطأ": "pysen.exceptions.InvalidConfigurationError",
    "بيسين_يكسيبتيونس_ينفاليد_مانيفيست_بويلدير_خطأ": "pysen.exceptions.InvalidManifestBuilderError",
    "بيسين_يكسيبتيونس_ينكومباتيبل_فيرسيون_خطأ": "pysen.exceptions.IncompatibleVersionError",
}

PYSEN_CONSTS = {
    "بيسين_بي_مودول_ENTRY_POINT_REGEX": "pysen.py_module.ENTRY_POINT_REGEX",
    "بيسين_بي_مودول_ID_REGEX": "pysen.py_module.ID_REGEX",
    "بيسين_بي_مودول_دوتيد_ID_REGEX": "pysen.py_module.DOTTED_ID_REGEX",
    "بيسين_بيبروجيكت_موديل_بلوجين_PATH_ROOT": "pysen.pyproject_model.PLUGIN_PATH_ROOT",
    "بيسين_تسجيل_وتيلس_PYSEN_لوجير_بريفيكس": "pysen.logging_utils.PYSEN_LOGGER_PREFIX",
    "بيسين_تسجيل_وتيلس_بروسيس_اوتبوت_لوجير_بريفيكس": "pysen.logging_utils.PROCESS_OUTPUT_LOGGER_PREFIX",
    "بيسين_تسجيل_وتيلس_ريبورتير_لوجير_بريفيكس": "pysen.logging_utils.REPORTER_LOGGER_PREFIX",
    "بيسين_كلي_CLI_ديسكريبتيون": "pysen.cli.CLI_DESCRIPTION",
}

IMPORT_MODULES = ['pysen', 'pysen.black', 'pysen.cli', 'pysen.cli_config', 'pysen.command', 'pysen.component', 'pysen.diagnostic', 'pysen.dist_version', 'pysen.dumper', 'pysen.error_lines', 'pysen.exceptions', 'pysen.ext.black_wrapper', 'pysen.ext.flake8_wrapper', 'pysen.ext.isort_wrapper', 'pysen.ext.mypy_wrapper', 'pysen.factory', 'pysen.flake8', 'pysen.git_utils', 'pysen.isort', 'pysen.lint_command', 'pysen.logging_utils', 'pysen.manifest', 'pysen.manifest_builder', 'pysen.mypy', 'pysen.path', 'pysen.plugin', 'pysen.plugin_loader', 'pysen.process_utils', 'pysen.py_module', 'pysen.py_version', 'pysen.pyproject', 'pysen.pyproject_model', 'pysen.reporter', 'pysen.runner', 'pysen.runner_options', 'pysen.setting', 'pysen.source']
IMPORT_CHECK = r"(?<![\w.])(?:pysen)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSEN_HELP = [
    "# pysen - مكتبة pysen للغة APL",
]

_PYSEN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pysen_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSEN_CONSTS:
        return PYSEN_CONSTS[word]
    if word in PYSEN_FUNCS:
        return PYSEN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSEN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSEN_TOKEN.sub(_pysen_replace, text)
