"""مولّد تلقائياً — مكتبة django_pg_migration_tools لـ APL.

مكتبة django_pg_migration_tools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_pg_migration_tools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_PG_MIGRATION_TOOLS_FUNCS = {
    "دجانجو_بج_ميجراتيون_تولس_تيمياوتس_DB_ستاتيمينت_مهلة_خطأ": "django_pg_migration_tools.timeouts.DBStatementTimeoutError",
    "دجانجو_بج_ميجراتيون_تولس_تيمياوتس_DB_قفل_مهلة_خطأ": "django_pg_migration_tools.timeouts.DBLockTimeoutError",
    "دجانجو_بج_ميجراتيون_تولس_تيمياوتس_DB_مهلة_خطأ": "django_pg_migration_tools.timeouts.DBTimeoutError",
    "دجانجو_بج_ميجراتيون_تولس_تيمياوتس_أغلق_ترانساكتيون_ليك_ينسيد_ترانساكتيون": "django_pg_migration_tools.timeouts.CloseTransactionLeakInsideTransaction",
    "دجانجو_بج_ميجراتيون_تولس_تيمياوتس_ابلي_تيمياوتس": "django_pg_migration_tools.timeouts.apply_timeouts",
    "دجانجو_بج_ميجراتيون_تولس_تيمياوتس_ريدوندانت_قفل_مهلة": "django_pg_migration_tools.timeouts.RedundantLockTimeout",
    "دجانجو_بج_ميجراتيون_تولس_تيمياوتس_مهلة_نوت_بروفيديد": "django_pg_migration_tools.timeouts.TimeoutNotProvided",
    "دجانجو_بج_ميجراتيون_تولس_تيمياوتس_مهلة_واس_نوت_بوسيتيف": "django_pg_migration_tools.timeouts.TimeoutWasNotPositive",
    "دجانجو_بج_ميجراتيون_تولس_تيمياوتس_ونسوبورتيد_مهلة_بيهافياور": "django_pg_migration_tools.timeouts.UnsupportedTimeoutBehaviour",
    "دجانجو_بج_ميجراتيون_تولس_ماناجيمينت_كوماندس_ميجرات_ويث_تيمياوتس_إعادة_محاولة_حالة": "django_pg_migration_tools.management.commands.migrate_with_timeouts.RetryState",
    "دجانجو_بج_ميجراتيون_تولس_ماناجيمينت_كوماندس_ميجرات_ويث_تيمياوتس_إعادة_محاولة_رد_نداء": "django_pg_migration_tools.management.commands.migrate_with_timeouts.RetryCallback",
    "دجانجو_بج_ميجراتيون_تولس_ماناجيمينت_كوماندس_ميجرات_ويث_تيمياوتس_قفل_الريدي_اكويريد": "django_pg_migration_tools.management.commands.migrate_with_timeouts.LockAlreadyAcquired",
    "دجانجو_بج_ميجراتيون_تولس_ماناجيمينت_كوماندس_ميجرات_ويث_تيمياوتس_كوماند": "django_pg_migration_tools.management.commands.migrate_with_timeouts.Command",
    "دجانجو_بج_ميجراتيون_تولس_ماناجيمينت_كوماندس_ميجرات_ويث_تيمياوتس_كوماند_أضف_ارجومينتس": "django_pg_migration_tools.management.commands.migrate_with_timeouts.Command.add_arguments",
    "دجانجو_بج_ميجراتيون_تولس_ماناجيمينت_كوماندس_ميجرات_ويث_تيمياوتس_كوماند_هاندل": "django_pg_migration_tools.management.commands.migrate_with_timeouts.Command.handle",
    "دجانجو_بج_ميجراتيون_تولس_ماناجيمينت_كوماندس_ميجرات_ويث_تيمياوتس_لوكينج": "django_pg_migration_tools.management.commands.migrate_with_timeouts.Locking",
    "دجانجو_بج_ميجراتيون_تولس_ماناجيمينت_كوماندس_ميجرات_ويث_تيمياوتس_لوكينج_اكوير_ادفيسوري_سيسيون_قفل": "django_pg_migration_tools.management.commands.migrate_with_timeouts.Locking.acquire_advisory_session_lock",
    "دجانجو_بج_ميجراتيون_تولس_ماناجيمينت_كوماندس_ميجرات_ويث_تيمياوتس_ماكسيموم_ريتريس_ريتشيد": "django_pg_migration_tools.management.commands.migrate_with_timeouts.MaximumRetriesReached",
    "دجانجو_بج_ميجراتيون_تولس_ماناجيمينت_كوماندس_ميجرات_ويث_تيمياوتس_مهلة_إعادة_محاولة_خيارات": "django_pg_migration_tools.management.commands.migrate_with_timeouts.TimeoutRetryOptions",
    "دجانجو_بج_ميجراتيون_تولس_ماناجيمينت_كوماندس_ميجرات_ويث_تيمياوتس_مهلة_إعادة_محاولة_خيارات_فاليدات": "django_pg_migration_tools.management.commands.migrate_with_timeouts.TimeoutRetryOptions.validate",
    "دجانجو_بج_ميجراتيون_تولس_ماناجيمينت_كوماندس_ميجرات_ويث_تيمياوتس_ميجرات_إعادة_محاولة_ستراتيجي": "django_pg_migration_tools.management.commands.migrate_with_timeouts.MigrateRetryStrategy",
    "دجانجو_بج_ميجراتيون_تولس_ماناجيمينت_كوماندس_ميجرات_ويث_تيمياوتس_ميجرات_إعادة_محاولة_ستراتيجي_انتظار": "django_pg_migration_tools.management.commands.migrate_with_timeouts.MigrateRetryStrategy.wait",
    "دجانجو_بج_ميجراتيون_تولس_ماناجيمينت_كوماندس_ميجرات_ويث_تيمياوتس_ميجرات_إعادة_محاولة_ستراتيجي_كان_ميجرات": "django_pg_migration_tools.management.commands.migrate_with_timeouts.MigrateRetryStrategy.can_migrate",
    "دجانجو_بج_ميجراتيون_تولس_ماناجيمينت_كوماندس_ميجرات_ويث_تيمياوتس_ميجرات_إعادة_محاولة_ستراتيجي_محاولة_رد_نداء": "django_pg_migration_tools.management.commands.migrate_with_timeouts.MigrateRetryStrategy.attempt_callback",
    "دجانجو_بج_ميجراتيون_تولس_ماناجيمينت_كوماندس_ميجرات_ويث_تيمياوتس_ميجرات_إعادة_محاولة_ستراتيجي_ينكريمينت_إعادة_محاولة_عدد": "django_pg_migration_tools.management.commands.migrate_with_timeouts.MigrateRetryStrategy.increment_retry_count",
    "دجانجو_بج_ميجراتيون_تولس_ماناجيمينت_كوماندس_ميجرات_ويث_تيمياوتس_ميجراتيون_مهلة_خيارات": "django_pg_migration_tools.management.commands.migrate_with_timeouts.MigrationTimeoutOptions",
    "دجانجو_بج_ميجراتيون_تولس_ماناجيمينت_كوماندس_ميجرات_ويث_تيمياوتس_ميجراتيون_مهلة_خيارات_فاليدات": "django_pg_migration_tools.management.commands.migrate_with_timeouts.MigrationTimeoutOptions.validate",
    "دجانجو_بج_ميجراتيون_تولس_ماناجيمينت_كوماندس_ميجرات_ويث_تيمياوتس_ميجراتيون_مهلة_خيارات_فروم_ديكتيوناري": "django_pg_migration_tools.management.commands.migrate_with_timeouts.MigrationTimeoutOptions.from_dictionary",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_بويلد_بوستجريس_يدينتيفير": "django_pg_migration_tools.operations.build_postgres_identifier",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_ساف_فهرس_وبيراتيون_ماناجير": "django_pg_migration_tools.operations.SafeIndexOperationManager",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_ساف_فهرس_وبيراتيون_ماناجير_سافير_أسقط_فهرس": "django_pg_migration_tools.operations.SafeIndexOperationManager.safer_drop_index",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_ساف_فهرس_وبيراتيون_ماناجير_سافير_إنشاء_فهرس": "django_pg_migration_tools.operations.SafeIndexOperationManager.safer_create_index",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_ساف_كونسترينت_وبيراتيون_ماناجير": "django_pg_migration_tools.operations.SafeConstraintOperationManager",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_ساف_كونسترينت_وبيراتيون_ماناجير_أسقط_تشيك_كونسترينت": "django_pg_migration_tools.operations.SafeConstraintOperationManager.drop_check_constraint",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_ساف_كونسترينت_وبيراتيون_ماناجير_أسقط_فريد_كونسترينت": "django_pg_migration_tools.operations.SafeConstraintOperationManager.drop_unique_constraint",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_ساف_كونسترينت_وبيراتيون_ماناجير_إنشاء_تشيك_كونسترينت": "django_pg_migration_tools.operations.SafeConstraintOperationManager.create_check_constraint",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_ساف_كونسترينت_وبيراتيون_ماناجير_إنشاء_فريد_كونسترينت": "django_pg_migration_tools.operations.SafeConstraintOperationManager.create_unique_constraint",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_أضف_تشيك_كونسترينت": "django_pg_migration_tools.operations.SaferAddCheckConstraint",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_أضف_تشيك_كونسترينت_داتاباس_باكواردس": "django_pg_migration_tools.operations.SaferAddCheckConstraint.database_backwards",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_أضف_تشيك_كونسترينت_داتاباس_فورواردس": "django_pg_migration_tools.operations.SaferAddCheckConstraint.database_forwards",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_أضف_تشيك_كونسترينت_ديسكريب": "django_pg_migration_tools.operations.SaferAddCheckConstraint.describe",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_أضف_فريد_كونسترينت": "django_pg_migration_tools.operations.SaferAddUniqueConstraint",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_أضف_فريد_كونسترينت_داتاباس_باكواردس": "django_pg_migration_tools.operations.SaferAddUniqueConstraint.database_backwards",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_أضف_فريد_كونسترينت_داتاباس_فورواردس": "django_pg_migration_tools.operations.SaferAddUniqueConstraint.database_forwards",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_أضف_فريد_كونسترينت_ديسكريب": "django_pg_migration_tools.operations.SaferAddUniqueConstraint.describe",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_أضف_فهرس_كونكورينتلي": "django_pg_migration_tools.operations.SaferAddIndexConcurrently",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_أضف_فهرس_كونكورينتلي_داتاباس_باكواردس": "django_pg_migration_tools.operations.SaferAddIndexConcurrently.database_backwards",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_أضف_فهرس_كونكورينتلي_داتاباس_فورواردس": "django_pg_migration_tools.operations.SaferAddIndexConcurrently.database_forwards",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_أضف_فهرس_كونكورينتلي_ديسكريب": "django_pg_migration_tools.operations.SaferAddIndexConcurrently.describe",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_أضف_فيلد_فوريجن_مفتاح": "django_pg_migration_tools.operations.SaferAddFieldForeignKey",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_أضف_فيلد_فوريجن_مفتاح_داتاباس_باكواردس": "django_pg_migration_tools.operations.SaferAddFieldForeignKey.database_backwards",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_أضف_فيلد_فوريجن_مفتاح_داتاباس_فورواردس": "django_pg_migration_tools.operations.SaferAddFieldForeignKey.database_forwards",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_أضف_فيلد_فوريجن_مفتاح_ديسكريب": "django_pg_migration_tools.operations.SaferAddFieldForeignKey.describe",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_أضف_فيلد_واحد_إلى_واحد": "django_pg_migration_tools.operations.SaferAddFieldOneToOne",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_أضف_فيلد_واحد_إلى_واحد_داتاباس_باكواردس": "django_pg_migration_tools.operations.SaferAddFieldOneToOne.database_backwards",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_أضف_فيلد_واحد_إلى_واحد_داتاباس_فورواردس": "django_pg_migration_tools.operations.SaferAddFieldOneToOne.database_forwards",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_أضف_فيلد_واحد_إلى_واحد_ديسكريب": "django_pg_migration_tools.operations.SaferAddFieldOneToOne.describe",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_احذف_تشيك_كونسترينت": "django_pg_migration_tools.operations.SaferRemoveCheckConstraint",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_احذف_تشيك_كونسترينت_داتاباس_باكواردس": "django_pg_migration_tools.operations.SaferRemoveCheckConstraint.database_backwards",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_احذف_تشيك_كونسترينت_داتاباس_فورواردس": "django_pg_migration_tools.operations.SaferRemoveCheckConstraint.database_forwards",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_احذف_تشيك_كونسترينت_ديسكريب": "django_pg_migration_tools.operations.SaferRemoveCheckConstraint.describe",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_احذف_فريد_كونسترينت": "django_pg_migration_tools.operations.SaferRemoveUniqueConstraint",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_احذف_فريد_كونسترينت_داتاباس_باكواردس": "django_pg_migration_tools.operations.SaferRemoveUniqueConstraint.database_backwards",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_احذف_فريد_كونسترينت_داتاباس_فورواردس": "django_pg_migration_tools.operations.SaferRemoveUniqueConstraint.database_forwards",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_احذف_فريد_كونسترينت_ديسكريب": "django_pg_migration_tools.operations.SaferRemoveUniqueConstraint.describe",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_احذف_فهرس_كونكورينتلي": "django_pg_migration_tools.operations.SaferRemoveIndexConcurrently",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_احذف_فهرس_كونكورينتلي_داتاباس_باكواردس": "django_pg_migration_tools.operations.SaferRemoveIndexConcurrently.database_backwards",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_احذف_فهرس_كونكورينتلي_داتاباس_فورواردس": "django_pg_migration_tools.operations.SaferRemoveIndexConcurrently.database_forwards",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_احذف_فهرس_كونكورينتلي_ديسكريب": "django_pg_migration_tools.operations.SaferRemoveIndexConcurrently.describe",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_احذف_فيلد_فوريجن_مفتاح": "django_pg_migration_tools.operations.SaferRemoveFieldForeignKey",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_احذف_فيلد_فوريجن_مفتاح_داتاباس_باكواردس": "django_pg_migration_tools.operations.SaferRemoveFieldForeignKey.database_backwards",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_احذف_فيلد_فوريجن_مفتاح_داتاباس_فورواردس": "django_pg_migration_tools.operations.SaferRemoveFieldForeignKey.database_forwards",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_احذف_فيلد_فوريجن_مفتاح_ديسكريب": "django_pg_migration_tools.operations.SaferRemoveFieldForeignKey.describe",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_التير_فيلد_ضبط_نوت_نول": "django_pg_migration_tools.operations.SaferAlterFieldSetNotNull",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_التير_فيلد_ضبط_نوت_نول_داتاباس_باكواردس": "django_pg_migration_tools.operations.SaferAlterFieldSetNotNull.database_backwards",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_التير_فيلد_ضبط_نوت_نول_داتاباس_فورواردس": "django_pg_migration_tools.operations.SaferAlterFieldSetNotNull.database_forwards",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_سافير_التير_فيلد_ضبط_نوت_نول_ديسكريب": "django_pg_migration_tools.operations.SaferAlterFieldSetNotNull.describe",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_فهرس_SQL_بويلدير": "django_pg_migration_tools.operations.IndexSQLBuilder",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_فهرس_SQL_بويلدير_إنشاء_سقل": "django_pg_migration_tools.operations.IndexSQLBuilder.create_sql",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_فهرس_SQL_بويلدير_احذف_سقل": "django_pg_migration_tools.operations.IndexSQLBuilder.remove_sql",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_فهرس_كويريس": "django_pg_migration_tools.operations.IndexQueries",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_فوريجن_مفتاح_ماناجير": "django_pg_migration_tools.operations.ForeignKeyManager",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_فوريجن_مفتاح_ماناجير_أسقط_فك_فيلد": "django_pg_migration_tools.operations.ForeignKeyManager.drop_fk_field",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_فوريجن_مفتاح_ماناجير_أضف_فك_فيلد": "django_pg_migration_tools.operations.ForeignKeyManager.add_fk_field",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_كولومن_كويريس": "django_pg_migration_tools.operations.ColumnQueries",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_كونسترينت_الريدي_يكسيستس": "django_pg_migration_tools.operations.ConstraintAlreadyExists",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_كونسترينت_كويريس": "django_pg_migration_tools.operations.ConstraintQueries",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_كونسترينت_نوت_سوبورتيد": "django_pg_migration_tools.operations.ConstraintNotSupported",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_كونسترينت_وبيراتيون_خطأ": "django_pg_migration_tools.operations.ConstraintOperationError",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_مهلة_كويريس": "django_pg_migration_tools.operations.TimeoutQueries",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_نولابيليتي_كويريس": "django_pg_migration_tools.operations.NullabilityQueries",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_نولس_ماناجير": "django_pg_migration_tools.operations.NullsManager",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_نولس_ماناجير_ضبط_نوت_نول": "django_pg_migration_tools.operations.NullsManager.set_not_null",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_نولس_ماناجير_ضبط_نول": "django_pg_migration_tools.operations.NullsManager.set_null",
    "دجانجو_بج_ميجراتيون_تولس_ينديكسيس_فريد_فهرس": "django_pg_migration_tools.indexes.UniqueIndex",
    "دجانجو_بج_ميجراتيون_تولس_ينديكسيس_فريد_فهرس_إنشاء_سقل": "django_pg_migration_tools.indexes.UniqueIndex.create_sql",
}

DJANGO_PG_MIGRATION_TOOLS_CONSTS = {
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_MAX_بوستجريس_يدينتيفير_LEN": "django_pg_migration_tools.operations.MAX_POSTGRES_IDENTIFIER_LEN",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_فهرس_كويريس_CHECK_VALID_INDEX": "django_pg_migration_tools.operations.IndexQueries.CHECK_VALID_INDEX",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_فهرس_كويريس_CHECK_ينفاليد_INDEX": "django_pg_migration_tools.operations.IndexQueries.CHECK_INVALID_INDEX",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_فهرس_كويريس_DROP_INDEX": "django_pg_migration_tools.operations.IndexQueries.DROP_INDEX",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_كولومن_كويريس_ALTER_TABLE_ADD_NULL_كولومن": "django_pg_migration_tools.operations.ColumnQueries.ALTER_TABLE_ADD_NULL_COLUMN",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_كولومن_كويريس_ALTER_TABLE_DROP_كولومن": "django_pg_migration_tools.operations.ColumnQueries.ALTER_TABLE_DROP_COLUMN",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_كولومن_كويريس_CHECK_كولومن_يكسيستس": "django_pg_migration_tools.operations.ColumnQueries.CHECK_COLUMN_EXISTS",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_كونسترينت_كويريس_ALTER_TABLE_ADD_NOT_VALID_FK": "django_pg_migration_tools.operations.ConstraintQueries.ALTER_TABLE_ADD_NOT_VALID_FK",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_كونسترينت_كويريس_ALTER_TABLE_DROP_كونسترينت": "django_pg_migration_tools.operations.ConstraintQueries.ALTER_TABLE_DROP_CONSTRAINT",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_كونسترينت_كويريس_ALTER_TABLE_فاليدات_كونسترينت": "django_pg_migration_tools.operations.ConstraintQueries.ALTER_TABLE_VALIDATE_CONSTRAINT",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_كونسترينت_كويريس_ALTER_TABLE_كونسترينت_NOT_NULL_NOT_VALID": "django_pg_migration_tools.operations.ConstraintQueries.ALTER_TABLE_CONSTRAINT_NOT_NULL_NOT_VALID",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_كونسترينت_كويريس_CHECK_كونسترينت_IS_NOT_VALID": "django_pg_migration_tools.operations.ConstraintQueries.CHECK_CONSTRAINT_IS_NOT_VALID",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_كونسترينت_كويريس_CHECK_كونسترينت_IS_VALID": "django_pg_migration_tools.operations.ConstraintQueries.CHECK_CONSTRAINT_IS_VALID",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_كونسترينت_كويريس_CHECK_يكسيستينج_كونسترينت": "django_pg_migration_tools.operations.ConstraintQueries.CHECK_EXISTING_CONSTRAINT",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_مهلة_كويريس_SET_LOCK_مهلة": "django_pg_migration_tools.operations.TimeoutQueries.SET_LOCK_TIMEOUT",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_مهلة_كويريس_SHOW_LOCK_مهلة": "django_pg_migration_tools.operations.TimeoutQueries.SHOW_LOCK_TIMEOUT",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_نولابيليتي_كويريس_ALTER_TABLE_DROP_NOT_NULL": "django_pg_migration_tools.operations.NullabilityQueries.ALTER_TABLE_DROP_NOT_NULL",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_نولابيليتي_كويريس_ALTER_TABLE_SET_NOT_NULL": "django_pg_migration_tools.operations.NullabilityQueries.ALTER_TABLE_SET_NOT_NULL",
    "دجانجو_بج_ميجراتيون_تولس_وبيراتيونس_نولابيليتي_كويريس_IS_كولومن_NOT_NULL": "django_pg_migration_tools.operations.NullabilityQueries.IS_COLUMN_NOT_NULL",
}

IMPORT_MODULES = ['django_pg_migration_tools', 'django_pg_migration_tools.indexes', 'django_pg_migration_tools.management.commands.migrate_with_timeouts', 'django_pg_migration_tools.operations', 'django_pg_migration_tools.timeouts']
IMPORT_CHECK = r"(?<![\w.])(?:django_pg_migration_tools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_PG_MIGRATION_TOOLS_HELP = [
    "# django_pg_migration_tools - مكتبة django_pg_migration_tools للغة APL",
]

_DJANGO_PG_MIGRATION_TOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_pg_migration_tools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_PG_MIGRATION_TOOLS_CONSTS:
        return DJANGO_PG_MIGRATION_TOOLS_CONSTS[word]
    if word in DJANGO_PG_MIGRATION_TOOLS_FUNCS:
        return DJANGO_PG_MIGRATION_TOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_PG_MIGRATION_TOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_PG_MIGRATION_TOOLS_TOKEN.sub(_django_pg_migration_tools_replace, text)
