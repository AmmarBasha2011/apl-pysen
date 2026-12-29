Last updated: 2026-12-08

# مكتبة pysen للغة APL

مكتبة pysen للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pysen`.

## التثبيت

```
عمار مكتبة تحميل pysen
```

أو من داخل مشروعك:

```apl
استورد pysen
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pysen`، فلازم تكون متسطبة:

```
pip install pysen
```

## الكلمات اللي بتضيفها

**202 عنصراً عربياً** (الدوال: 194، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيسين_بروسيس_وتيلس_أضف_بيثون_يكسيكوتابل` | `pysen.process_utils.add_python_executable` | دالة |
| `بيسين_بروسيس_وتيلس_شغّل` | `pysen.process_utils.run` | دالة |
| `بيسين_بلاك_بلاك` | `pysen.black.Black` | دالة |
| `بيسين_بلاك_بلاك_إنشاء_كوماند` | `pysen.black.Black.create_command` | دالة |
| `بيسين_بلاك_بلاك_كوماند` | `pysen.black.BlackCommand` | دالة |
| `بيسين_بلاك_بلاك_كوماند_شغّل_فيليس` | `pysen.black.BlackCommand.run_files` | دالة |
| `بيسين_بلاك_بلاك_يكسبورت_سيتينجس` | `pysen.black.Black.export_settings` | دالة |
| `بيسين_بلوجين_بلوجين_أساس` | `pysen.plugin.PluginBase` | دالة |
| `بيسين_بلوجين_بلوجين_أساس_حمّل` | `pysen.plugin.PluginBase.load` | دالة |
| `بيسين_بلوجين_لودير_حمّل_بلوجين` | `pysen.plugin_loader.load_plugin` | دالة |
| `بيسين_بلوجين_لودير_حمّل_فروم_ملف` | `pysen.plugin_loader.load_from_file` | دالة |
| `بيسين_بلوجين_لودير_حمّل_فروم_مودول` | `pysen.plugin_loader.load_from_module` | دالة |
| `بيسين_بي_فيرسيون_بيثون_فيرسيون` | `pysen.py_version.PythonVersion` | دالة |
| `بيسين_بي_فيرسيون_بيثون_فيرسيون_بارس_شورت_ريبريسينتاتيون` | `pysen.py_version.PythonVersion.parse_short_representation` | دالة |
| `بيسين_بي_فيرسيون_فيرسيون_ريبريسينتاتيون` | `pysen.py_version.VersionRepresentation` | دالة |
| `بيسين_بي_فيرسيون_فيرسيون_ريبريسينتاتيون_فروم_نص` | `pysen.py_version.VersionRepresentation.from_str` | دالة |
| `بيسين_بي_فيرسيون_فيرسيون_ريبريسينتاتيون_هل_كومباتيبل` | `pysen.py_version.VersionRepresentation.is_compatible` | دالة |
| `بيسين_بي_مودول_حمّل` | `pysen.py_module.load` | دالة |
| `بيسين_بيبروجيكت_جد_إعداد` | `pysen.pyproject.find_config` | دالة |
| `بيسين_بيبروجيكت_جد_إعداد_ريكورسيف` | `pysen.pyproject.find_config_recursive` | دالة |
| `بيسين_بيبروجيكت_جد_بيبروجيكت` | `pysen.pyproject.find_pyproject` | دالة |
| `بيسين_بيبروجيكت_حمّل_لينت_كومبونينتس` | `pysen.pyproject.load_lint_components` | دالة |
| `بيسين_بيبروجيكت_حمّل_مانيفيست` | `pysen.pyproject.load_manifest` | دالة |
| `بيسين_بيبروجيكت_ريسولف_لينت_إعداد_ينهيريتانك` | `pysen.pyproject.resolve_lint_config_inheritance` | دالة |
| `بيسين_بيبروجيكت_ريسولف_ينهيريتانك` | `pysen.pyproject.resolve_inheritance` | دالة |
| `بيسين_بيبروجيكت_موديل_إعداد` | `pysen.pyproject_model.Config` | دالة |
| `بيسين_بيبروجيكت_موديل_بارس` | `pysen.pyproject_model.parse` | دالة |
| `بيسين_بيبروجيكت_موديل_بلوجين_إعداد` | `pysen.pyproject_model.PluginConfig` | دالة |
| `بيسين_بيبروجيكت_موديل_جلب_تول_سيكتيون` | `pysen.pyproject_model.get_tool_section` | دالة |
| `بيسين_بيبروجيكت_موديل_لينت_إعداد` | `pysen.pyproject_model.LintConfig` | دالة |
| `بيسين_بيبروجيكت_موديل_لينت_إعداد_حدّث` | `pysen.pyproject_model.LintConfig.update` | دالة |
| `بيسين_بيبروجيكت_موديل_يملك_تول_سيكتيون` | `pysen.pyproject_model.has_tool_section` | دالة |
| `بيسين_تسجيل_وتيلس_جلب_بروسيس_اوتبوت_لوجير` | `pysen.logging_utils.get_process_output_logger` | دالة |
| `بيسين_تسجيل_وتيلس_جلب_ريبورتير_لوجير` | `pysen.logging_utils.get_reporter_logger` | دالة |
| `بيسين_تسجيل_وتيلس_سيتوب_لوجير` | `pysen.logging_utils.setup_logger` | دالة |
| `بيسين_تسجيل_وتيلس_كوماند_تسجيل_خيارات` | `pysen.logging_utils.CommandLoggingOptions` | دالة |
| `بيسين_تسجيل_وتيلس_كوماند_تسجيل_خيارات_بدء_تسجيل` | `pysen.logging_utils.CommandLoggingOptions.start_logging` | دالة |
| `بيسين_جيت_وتيلس_تشيك_تراكيد` | `pysen.git_utils.check_tracked` | دالة |
| `بيسين_جيت_وتيلس_تشيك_جيت_افيلابل` | `pysen.git_utils.check_git_available` | دالة |
| `بيسين_جيت_وتيلس_جيت_ريبوسيتوري_نوت_فاوند_خطأ` | `pysen.git_utils.GitRepositoryNotFoundError` | دالة |
| `بيسين_خطأ_أسطر_بارس_خطأ_أسطر` | `pysen.error_lines.parse_error_lines` | دالة |
| `بيسين_خطأ_أسطر_بارس_خطأ_ديفس` | `pysen.error_lines.parse_error_diffs` | دالة |
| `بيسين_دومبير_فرّغ` | `pysen.dumper.dump` | دالة |
| `بيسين_دومبير_فرّغ_تومل` | `pysen.dumper.dump_toml` | دالة |
| `بيسين_دومبير_فرّغ_كفج` | `pysen.dumper.dump_cfg` | دالة |
| `بيسين_دياجنوستيك_دياجنوستيك` | `pysen.diagnostic.Diagnostic` | دالة |
| `بيسين_دياجنوستيك_دياجنوستيك_فورماتير` | `pysen.diagnostic.DiagnosticFormatter` | دالة |
| `بيسين_دياجنوستيك_دياجنوستيك_فورماتير_فورمات` | `pysen.diagnostic.DiagnosticFormatter.format` | دالة |
| `بيسين_ديست_فيرسيون_جلب_فيرسيون` | `pysen.dist_version.get_version` | دالة |
| `بيسين_رونير_خيارات_شغّل_خيارات` | `pysen.runner_options.RunOptions` | دالة |
| `بيسين_رونير_خيارات_مسار_كونتيكست` | `pysen.runner_options.PathContext` | دالة |
| `بيسين_رونير_رونير` | `pysen.runner.Runner` | دالة |
| `بيسين_رونير_رونير_بارس_مانيفيست_ارجومينتس` | `pysen.runner.Runner.parse_manifest_arguments` | دالة |
| `بيسين_رونير_رونير_جلب_تارجيتس` | `pysen.runner.Runner.get_targets` | دالة |
| `بيسين_رونير_رونير_سيتوب_مانيفيست_ارجبارس` | `pysen.runner.Runner.setup_manifest_argparse` | دالة |
| `بيسين_رونير_رونير_شغّل` | `pysen.runner.Runner.run` | دالة |
| `بيسين_رونير_رونير_يكسبورت_سيتينجس` | `pysen.runner.Runner.export_settings` | دالة |
| `بيسين_رونير_شغّل_تارجيت` | `pysen.runner.run_target` | دالة |
| `بيسين_ريبورتير_ريبورتير` | `pysen.reporter.Reporter` | دالة |
| `بيسين_ريبورتير_ريبورتير_ريبورت_دياجنوستيكس` | `pysen.reporter.Reporter.report_diagnostics` | دالة |
| `بيسين_ريبورتير_ريبورتير_ريبورت_كوماند` | `pysen.reporter.Reporter.report_command` | دالة |
| `بيسين_ريبورتير_ريبورتير_ضبط_نتيجة` | `pysen.reporter.Reporter.set_result` | دالة |
| `بيسين_ريبورتير_ريبورتير_فاكتوري` | `pysen.reporter.ReporterFactory` | دالة |
| `بيسين_ريبورتير_ريبورتير_فاكتوري_إنشاء` | `pysen.reporter.ReporterFactory.create` | دالة |
| `بيسين_ريبورتير_ريبورتير_فاكتوري_تسجيل_هاندليرس` | `pysen.reporter.ReporterFactory.logging_handlers` | دالة |
| `بيسين_ريبورتير_ريبورتير_فاكتوري_فورمات_خطأ_سوماري` | `pysen.reporter.ReporterFactory.format_error_summary` | دالة |
| `بيسين_ريبورتير_ريبورتير_فاكتوري_فورمات_دياجنوستيك_سوماري` | `pysen.reporter.ReporterFactory.format_diagnostic_summary` | دالة |
| `بيسين_ريبورتير_ريبورتير_فاكتوري_فورمات_سوماري` | `pysen.reporter.ReporterFactory.format_summary` | دالة |
| `بيسين_ريبورتير_ريبورتير_فاكتوري_يملك_خطأ` | `pysen.reporter.ReporterFactory.has_error` | دالة |
| `بيسين_ساورك_ساورك` | `pysen.source.Source` | دالة |
| `بيسين_ساورك_ساورك_أضف_استثناء` | `pysen.source.Source.add_exclude` | دالة |
| `بيسين_ساورك_ساورك_أضف_تضمين` | `pysen.source.Source.add_include` | دالة |
| `بيسين_ساورك_ساورك_احذف_استثناء` | `pysen.source.Source.remove_exclude` | دالة |
| `بيسين_ساورك_ساورك_احذف_تضمين` | `pysen.source.Source.remove_include` | دالة |
| `بيسين_ساورك_ساورك_انسخ` | `pysen.source.Source.copy` | دالة |
| `بيسين_ساورك_ساورك_تكرار_استثناء_ينتريس` | `pysen.source.Source.iter_exclude_entries` | دالة |
| `بيسين_ساورك_ساورك_تكرار_تضمين_ينتريس` | `pysen.source.Source.iter_include_entries` | دالة |
| `بيسين_ساورك_ساورك_ريسولف_فيليس` | `pysen.source.Source.resolve_files` | دالة |
| `بيسين_ساورك_ساورك_ينتري_سيتينج` | `pysen.source.SourceEntrySetting` | دالة |
| `بيسين_ساورك_يكستينسيون_صفّي` | `pysen.source.extension_filter` | دالة |
| `بيسين_سيتينج_إلى_داش_كاس` | `pysen.setting.to_dash_case` | دالة |
| `بيسين_سيتينج_سيتينج_أساس` | `pysen.setting.SettingBase` | دالة |
| `بيسين_سيتينج_سيتينج_أساس_اسديكت` | `pysen.setting.SettingBase.asdict` | دالة |
| `بيسين_سيتينج_سيتينج_ملف` | `pysen.setting.SettingFile` | دالة |
| `بيسين_سيتينج_سيتينج_ملف_اس_قاموس` | `pysen.setting.SettingFile.as_dict` | دالة |
| `بيسين_سيتينج_سيتينج_ملف_جلب_سيكتيون` | `pysen.setting.SettingFile.get_section` | دالة |
| `بيسين_سيتينج_سيتينج_ملف_حدّث_حسب_ينتري` | `pysen.setting.SettingFile.update_by_entry` | دالة |
| `بيسين_سيتينج_سيتينج_ملف_ضبط_سيكتيون` | `pysen.setting.SettingFile.set_section` | دالة |
| `بيسين_سيتينج_سيتينج_ملف_ينتريس` | `pysen.setting.SettingFile.entries` | دالة |
| `بيسين_شغّل` | `pysen.run` | دالة |
| `بيسين_فاكتوري_كونفيجور_لينت` | `pysen.factory.configure_lint` | دالة |
| `بيسين_فاكتوري_كونفيجور_لينت_خيارات` | `pysen.factory.ConfigureLintOptions` | دالة |
| `بيسين_فاكتوري_ميبي_مودول_خيار` | `pysen.factory.MypyModuleOption` | دالة |
| `بيسين_فاكتوري_ميبي_مودول_خيار_جلب_سيتينج` | `pysen.factory.MypyModuleOption.get_setting` | دالة |
| `بيسين_فلاك_8_فلاك_8` | `pysen.flake8.Flake8` | دالة |
| `بيسين_فلاك_8_فلاك_8_إنشاء_كوماند` | `pysen.flake8.Flake8.create_command` | دالة |
| `بيسين_فلاك_8_فلاك_8_كوماند` | `pysen.flake8.Flake8Command` | دالة |
| `بيسين_فلاك_8_فلاك_8_كوماند_شغّل_فيليس` | `pysen.flake8.Flake8Command.run_files` | دالة |
| `بيسين_فلاك_8_فلاك_8_يكسبورت_سيتينجس` | `pysen.flake8.Flake8.export_settings` | دالة |
| `بيسين_كلي_إعداد_بارس` | `pysen.cli_config.parse` | دالة |
| `بيسين_كلي_إعداد_كلي_إعداد` | `pysen.cli_config.CliConfig` | دالة |
| `بيسين_كلي_بروسيس_اوتبوت_نمط` | `pysen.cli.ProcessOutputMode` | دالة |
| `بيسين_كلي_سجل_ليفيل` | `pysen.cli.LogLevel` | دالة |
| `بيسين_كلي_كلي` | `pysen.cli.cli` | دالة |
| `بيسين_كوماند_تشيك_كوماند_ينستاليد` | `pysen.command.check_command_installed` | دالة |
| `بيسين_كوماند_كوماند_أساس` | `pysen.command.CommandBase` | دالة |
| `بيسين_كوماند_كوماند_أساس_شغّل` | `pysen.command.CommandBase.run` | دالة |
| `بيسين_كوماند_كوماند_أساس_شغّل_فيليس` | `pysen.command.CommandBase.run_files` | دالة |
| `بيسين_كومبونينت_كومبونينت_أساس` | `pysen.component.ComponentBase` | دالة |
| `بيسين_كومبونينت_كومبونينت_أساس_إنشاء_كوماند` | `pysen.component.ComponentBase.create_command` | دالة |
| `بيسين_كومبونينت_كومبونينت_أساس_يكسبورت_سيتينجس` | `pysen.component.ComponentBase.export_settings` | دالة |
| `بيسين_كومبونينت_لينت_كومبونينت_أساس` | `pysen.component.LintComponentBase` | دالة |
| `بيسين_لينت_كوماند_سينجل_ملف_فورمات_كوماند_أساس` | `pysen.lint_command.SingleFileFormatCommandBase` | دالة |
| `بيسين_لينت_كوماند_سينجل_ملف_فورمات_كوماند_أساس_تشيك` | `pysen.lint_command.SingleFileFormatCommandBase.check` | دالة |
| `بيسين_لينت_كوماند_سينجل_ملف_فورمات_كوماند_أساس_فورمات` | `pysen.lint_command.SingleFileFormatCommandBase.format` | دالة |
| `بيسين_لينت_كوماند_سينجل_ملف_لينت_كوماند_أساس` | `pysen.lint_command.SingleFileLintCommandBase` | دالة |
| `بيسين_لينت_كوماند_سينجل_ملف_لينت_كوماند_أساس_تشيك` | `pysen.lint_command.SingleFileLintCommandBase.check` | دالة |
| `بيسين_لينت_كوماند_سينجل_ملف_لينت_كوماند_أساس_شغّل_فيليس` | `pysen.lint_command.SingleFileLintCommandBase.run_files` | دالة |
| `بيسين_لينت_كوماند_سينجل_ملف_لينت_كوماند_أساس_صفّي` | `pysen.lint_command.SingleFileLintCommandBase.filter` | دالة |
| `بيسين_لينت_كوماند_لينت_كوماند_أساس` | `pysen.lint_command.LintCommandBase` | دالة |
| `بيسين_لينت_كوماند_لينت_كوماند_أساس_جيت_ينابليد` | `pysen.lint_command.LintCommandBase.git_enabled` | دالة |
| `بيسين_مانيفيست_بويلدير_بويلد` | `pysen.manifest_builder.build` | دالة |
| `بيسين_مانيفيست_جلب_تارجيت` | `pysen.manifest.get_target` | دالة |
| `بيسين_مانيفيست_جلب_تارجيتس` | `pysen.manifest.get_targets` | دالة |
| `بيسين_مانيفيست_مانيفيست` | `pysen.manifest.Manifest` | دالة |
| `بيسين_مانيفيست_مانيفيست_أساس` | `pysen.manifest.ManifestBase` | دالة |
| `بيسين_مانيفيست_مانيفيست_أساس_جلب_تارجيت` | `pysen.manifest.ManifestBase.get_target` | دالة |
| `بيسين_مانيفيست_مانيفيست_أساس_جلب_تارجيتس` | `pysen.manifest.ManifestBase.get_targets` | دالة |
| `بيسين_مانيفيست_مانيفيست_أساس_كونفيجور_بارسير` | `pysen.manifest.ManifestBase.configure_parser` | دالة |
| `بيسين_مانيفيست_مانيفيست_أساس_يكسبورت_سيتينجس` | `pysen.manifest.ManifestBase.export_settings` | دالة |
| `بيسين_مانيفيست_مانيفيست_جلب_تارجيت` | `pysen.manifest.Manifest.get_target` | دالة |
| `بيسين_مانيفيست_مانيفيست_جلب_تارجيتس` | `pysen.manifest.Manifest.get_targets` | دالة |
| `بيسين_مانيفيست_مانيفيست_جلب_كومبونينت` | `pysen.manifest.Manifest.get_component` | دالة |
| `بيسين_مانيفيست_مانيفيست_خيارات` | `pysen.manifest.ManifestOptions` | دالة |
| `بيسين_مانيفيست_مانيفيست_خيارات_فروم_بارسيد_ارجومينتس` | `pysen.manifest.ManifestOptions.from_parsed_arguments` | دالة |
| `بيسين_مانيفيست_مانيفيست_خيارات_كونفيجور_بارسير` | `pysen.manifest.ManifestOptions.configure_parser` | دالة |
| `بيسين_مانيفيست_مانيفيست_كونفيجور_بارسير` | `pysen.manifest.Manifest.configure_parser` | دالة |
| `بيسين_مانيفيست_مانيفيست_يكسبورت_سيتينجس` | `pysen.manifest.Manifest.export_settings` | دالة |
| `بيسين_مانيفيست_يكسبورت_سيتينجس` | `pysen.manifest.export_settings` | دالة |
| `بيسين_مسار_تشانج_دير` | `pysen.path.change_dir` | دالة |
| `بيسين_مسار_جلب_ريلاتيف_مسار` | `pysen.path.get_relative_path` | دالة |
| `بيسين_مسار_ريسولف_مسار` | `pysen.path.resolve_path` | دالة |
| `بيسين_مسار_هل_كوفيريد` | `pysen.path.is_covered` | دالة |
| `بيسين_مسار_هل_كونتينيد` | `pysen.path.is_contained` | دالة |
| `بيسين_مسار_وراب_مسار` | `pysen.path.wrap_path` | دالة |
| `بيسين_ميبي_ميبي` | `pysen.mypy.Mypy` | دالة |
| `بيسين_ميبي_ميبي_إنشاء_كوماند` | `pysen.mypy.Mypy.create_command` | دالة |
| `بيسين_ميبي_ميبي_بريسيت` | `pysen.mypy.MypyPreset` | دالة |
| `بيسين_ميبي_ميبي_بريسيت_جلب_سيتينج` | `pysen.mypy.MypyPreset.get_setting` | دالة |
| `بيسين_ميبي_ميبي_كوماند` | `pysen.mypy.MypyCommand` | دالة |
| `بيسين_ميبي_ميبي_كوماند_شغّل_فيليس` | `pysen.mypy.MypyCommand.run_files` | دالة |
| `بيسين_ميبي_ميبي_يكسبورت_سيتينجس` | `pysen.mypy.Mypy.export_settings` | دالة |
| `بيسين_يسورت_يسورت` | `pysen.isort.Isort` | دالة |
| `بيسين_يسورت_يسورت_إنشاء_كوماند` | `pysen.isort.Isort.create_command` | دالة |
| `بيسين_يسورت_يسورت_كوماند` | `pysen.isort.IsortCommand` | دالة |
| `بيسين_يسورت_يسورت_كوماند_شغّل_فيليس` | `pysen.isort.IsortCommand.run_files` | دالة |
| `بيسين_يسورت_يسورت_يكسبورت_سيتينجس` | `pysen.isort.Isort.export_settings` | دالة |
| `بيسين_يكست_بلاك_غلاف_بلاك_سيتينج` | `pysen.ext.black_wrapper.BlackSetting` | دالة |
| `بيسين_يكست_بلاك_غلاف_بلاك_سيتينج_افتراضي` | `pysen.ext.black_wrapper.BlackSetting.default` | دالة |
| `بيسين_يكست_بلاك_غلاف_بلاك_سيتينج_يكسبورت` | `pysen.ext.black_wrapper.BlackSetting.export` | دالة |
| `بيسين_يكست_بلاك_غلاف_شغّل` | `pysen.ext.black_wrapper.run` | دالة |
| `بيسين_يكست_فلاك_8_غلاف_شغّل` | `pysen.ext.flake8_wrapper.run` | دالة |
| `بيسين_يكست_فلاك_8_غلاف_فلاك_8_سيتينج` | `pysen.ext.flake8_wrapper.Flake8Setting` | دالة |
| `بيسين_يكست_فلاك_8_غلاف_فلاك_8_سيتينج_إلى_بلاك_كومباتيبل` | `pysen.ext.flake8_wrapper.Flake8Setting.to_black_compatible` | دالة |
| `بيسين_يكست_فلاك_8_غلاف_فلاك_8_سيتينج_افتراضي` | `pysen.ext.flake8_wrapper.Flake8Setting.default` | دالة |
| `بيسين_يكست_فلاك_8_غلاف_فلاك_8_سيتينج_يكسبورت` | `pysen.ext.flake8_wrapper.Flake8Setting.export` | دالة |
| `بيسين_يكست_ميبي_غلاف_شغّل` | `pysen.ext.mypy_wrapper.run` | دالة |
| `بيسين_يكست_ميبي_غلاف_ميبي_بلوجين` | `pysen.ext.mypy_wrapper.MypyPlugin` | دالة |
| `بيسين_يكست_ميبي_غلاف_ميبي_بلوجين_اس_إعداد` | `pysen.ext.mypy_wrapper.MypyPlugin.as_config` | دالة |
| `بيسين_يكست_ميبي_غلاف_ميبي_تارجيت` | `pysen.ext.mypy_wrapper.MypyTarget` | دالة |
| `بيسين_يكست_ميبي_غلاف_ميبي_سيتينج` | `pysen.ext.mypy_wrapper.MypySetting` | دالة |
| `بيسين_يكست_ميبي_غلاف_ميبي_سيتينج_صارم` | `pysen.ext.mypy_wrapper.MypySetting.strict` | دالة |
| `بيسين_يكست_ميبي_غلاف_ميبي_سيتينج_فيري_صارم` | `pysen.ext.mypy_wrapper.MypySetting.very_strict` | دالة |
| `بيسين_يكست_ميبي_غلاف_ميبي_سيتينج_يكسبورت` | `pysen.ext.mypy_wrapper.MypySetting.export` | دالة |
| `بيسين_يكست_ميبي_غلاف_ميبي_سيتينج_ينتري` | `pysen.ext.mypy_wrapper.MypySetting.entry` | دالة |
| `بيسين_يكست_ميبي_غلاف_ميبي_فولو_يمبورتس` | `pysen.ext.mypy_wrapper.MypyFollowImports` | دالة |
| `بيسين_يكست_يسورت_غلاف_شغّل` | `pysen.ext.isort_wrapper.run` | دالة |
| `بيسين_يكست_يسورت_غلاف_يسورت_سيتينج` | `pysen.ext.isort_wrapper.IsortSetting` | دالة |
| `بيسين_يكست_يسورت_غلاف_يسورت_سيتينج_إلى_بلاك_كومباتيبل` | `pysen.ext.isort_wrapper.IsortSetting.to_black_compatible` | دالة |
| `بيسين_يكست_يسورت_غلاف_يسورت_سيتينج_افتراضي` | `pysen.ext.isort_wrapper.IsortSetting.default` | دالة |
| `بيسين_يكست_يسورت_غلاف_يسورت_سيتينج_يكسبورت` | `pysen.ext.isort_wrapper.IsortSetting.export` | دالة |
| `بيسين_يكست_يسورت_غلاف_يسورت_سيكتيون_اسم` | `pysen.ext.isort_wrapper.IsortSectionName` | دالة |
| `بيسين_يكسيبتيونس_بيسين_خطأ` | `pysen.exceptions.PysenError` | دالة |
| `بيسين_يكسيبتيونس_بيسين_سيكتيون_نوت_فاوند_خطأ` | `pysen.exceptions.PysenSectionNotFoundError` | دالة |
| `بيسين_يكسيبتيونس_ديستريبوتيون_نوت_فاوند` | `pysen.exceptions.DistributionNotFound` | دالة |
| `بيسين_يكسيبتيونس_شغّل_تارجيت_ملف_نوت_سوبورتيد` | `pysen.exceptions.RunTargetFileNotSupported` | دالة |
| `بيسين_يكسيبتيونس_كوماند_نوت_فاوند_خطأ` | `pysen.exceptions.CommandNotFoundError` | دالة |
| `بيسين_يكسيبتيونس_ونيكسبيكتيد_خطأ_فورمات` | `pysen.exceptions.UnexpectedErrorFormat` | دالة |
| `بيسين_يكسيبتيونس_ينفاليد_بلوجين_خطأ` | `pysen.exceptions.InvalidPluginError` | دالة |
| `بيسين_يكسيبتيونس_ينفاليد_كوماند_اسم_خطأ` | `pysen.exceptions.InvalidCommandNameError` | دالة |
| `بيسين_يكسيبتيونس_ينفاليد_كومبونينت_اسم` | `pysen.exceptions.InvalidComponentName` | دالة |
| `بيسين_يكسيبتيونس_ينفاليد_كونفيجوراتيون_خطأ` | `pysen.exceptions.InvalidConfigurationError` | دالة |
| `بيسين_يكسيبتيونس_ينفاليد_مانيفيست_بويلدير_خطأ` | `pysen.exceptions.InvalidManifestBuilderError` | دالة |
| `بيسين_يكسيبتيونس_ينكومباتيبل_فيرسيون_خطأ` | `pysen.exceptions.IncompatibleVersionError` | دالة |
| `بيسين_بي_مودول_ENTRY_POINT_REGEX` | `pysen.py_module.ENTRY_POINT_REGEX` | ثابت |
| `بيسين_بي_مودول_ID_REGEX` | `pysen.py_module.ID_REGEX` | ثابت |
| `بيسين_بي_مودول_دوتيد_ID_REGEX` | `pysen.py_module.DOTTED_ID_REGEX` | ثابت |
| `بيسين_بيبروجيكت_موديل_بلوجين_PATH_ROOT` | `pysen.pyproject_model.PLUGIN_PATH_ROOT` | ثابت |
| `بيسين_تسجيل_وتيلس_PYSEN_لوجير_بريفيكس` | `pysen.logging_utils.PYSEN_LOGGER_PREFIX` | ثابت |
| `بيسين_تسجيل_وتيلس_بروسيس_اوتبوت_لوجير_بريفيكس` | `pysen.logging_utils.PROCESS_OUTPUT_LOGGER_PREFIX` | ثابت |
| `بيسين_تسجيل_وتيلس_ريبورتير_لوجير_بريفيكس` | `pysen.logging_utils.REPORTER_LOGGER_PREFIX` | ثابت |
| `بيسين_كلي_CLI_ديسكريبتيون` | `pysen.cli.CLI_DESCRIPTION` | ثابت |
