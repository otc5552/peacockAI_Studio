#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""اختبار شامل لجميع وحدات المشروع"""

print('🔍 اختبار جميع الوحدات:\n')

try:
    # 1. Planner
    from core.orchestrator.planner import Planner
    planner = Planner()
    plan = planner.create_plan('أريد موقع')
    print('✅ Planner: %d خطوات' % len(plan))
except Exception as e:
    print('❌ Planner: %s' % str(e))

try:
    # 2. Executor
    from core.orchestrator.executor import Executor
    executor = Executor()
    result = executor.execute_plan(plan)
    print('✅ Executor: تم تنفيذ %d خطوات' % len(result))
except Exception as e:
    print('❌ Executor: %s' % str(e))

try:
    # 3. Reflector
    from core.orchestrator.reflector import Reflector
    reflector = Reflector()
    reflection = reflector.reflect('اختبار')
    print('✅ Reflector: %s' % reflection['status'])
except Exception as e:
    print('❌ Reflector: %s' % str(e))

try:
    # 4. Registry
    from core.tools.registry import register_tool, list_tools
    register_tool('test', lambda x: x*2, 'أداة اختبار')
    print('✅ Registry: %d أدوات' % len(list_tools()))
except Exception as e:
    print('❌ Registry: %s' % str(e))

try:
    # 5. Scanner
    from core.workspace.scanner import WorkspaceScanner
    scanner = WorkspaceScanner('.')
    scan = scanner.scan()
    print('✅ Scanner: %d ملف' % scan['total_files'])
except Exception as e:
    print('❌ Scanner: %s' % str(e))

try:
    # 6. Memory
    from core.memory.memory import Memory
    memory = Memory()
    print('✅ Memory: محمل بنجاح')
except Exception as e:
    print('❌ Memory: %s' % str(e))

try:
    # 7. Models
    from core.models.qwen import ask_qwen
    from core.models.deepseek import ask_deepseek
    print('✅ Models: محمل بنجاح')
except Exception as e:
    print('❌ Models: %s' % str(e))

try:
    # 8. Tools
    from core.tools.file_tools import write_file, read_file
    from core.tools.project_tools import ProjectManager
    from core.tools.terminal_tools import run_command
    print('✅ Tools: محمل بنجاح')
except Exception as e:
    print('❌ Tools: %s' % str(e))

try:
    # 9. Workspace
    from core.workspace.indexer import WorkspaceIndexer
    from core.workspace.summarizer import WorkspaceSummarizer
    print('✅ Workspace: محمل بنجاح')
except Exception as e:
    print('❌ Workspace: %s' % str(e))

print('\n✅ اختبار اكتمل بنجاح!')
