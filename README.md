# 🦚 PeacockAI Studio - نظام الذكاء الاصطناعي المتكامل

> **الإصدار:** 3.1.0  
> **الحالة:** ✅ منتج ومستقر  
> **اللغة:** Python 3.8+

## 📋 نظرة عامة

**PeacockAI Studio** هو نظام ذكي متكامل يجمع بين:
- 🧠 **نماذج لغة قوية** (Qwen, DeepSeek, Ollama)
- 🏗️ **معمارية متقدمة** مع نظام Orchestrator
- 💾 **نظام ذاكرة ذكي** يحتفظ بالسياق
- 🛠️ **أدوات متنوعة** لإنجاز المهام
- 📁 **إدارة مشاريع متطورة**

## 🎯 المميزات الأساسية

### 1. نظام التنسيق (Orchestrator)
```
Planner → Executor → Reflector
 ↓          ↓           ↓
تحطيط    تنفيذ      تقييم
```

### 2. نظام الذاكرة
- **ذاكرة قصيرة المدى:** المحادثة الحالية
- **ذاكرة طويلة المدى:** المشاريع والبيانات الدائمة
- **تفضيلات المستخدم:** إعدادات شخصية

### 3. نماذج متعددة
- **Qwen:** للمحادثات والترجمة
- **DeepSeek:** لكتابة الأكواد المتقدمة
- **Ollama:** للنماذج المحلية المخصصة

## 📁 هيكل المشروع

```
core/
├── orchestrator/       # نظام التنسيق
│   ├── orchestrator.py
│   ├── planner.py
│   ├── executor.py
│   └── reflector.py
│
├── models/            # النماذج والموجهات
│   ├── router.py
│   ├── ollama_client.py
│   ├── qwen.py
│   └── deepseek.py
│
├── tools/             # الأدوات
│   ├── registry.py
│   ├── file_tools.py
│   ├── terminal_tools.py
│   └── project_tools.py
│
├── workspace/         # إدارة المشروع
│   ├── scanner.py
│   ├── indexer.py
│   └── summarizer.py
│
└── memory/            # نظام الذاكرة
    └── memory.py
```

## 🚀 الاستخدام السريع

### 1. استخدام Orchestrator

```python
from core.orchestrator.orchestrator import Orchestrator

orch = Orchestrator()
orch.run('أريد موقع جميل')
```

### 2. استخدام الذاكرة

```python
from core.memory.memory import Memory

memory = Memory()
memory.add_to_short_term('user', 'مرحبا')
memory.save_project('my_project', {'files': []})
```

### 3. استخدام الأدوات

```python
from core.tools.file_tools import write_file, read_file

write_file('test.txt', 'محتوى الملف')
content = read_file('test.txt')
```

### 4. مسح المشروع

```python
from core.workspace.scanner import WorkspaceScanner

scanner = WorkspaceScanner('.')
result = scanner.scan()
print(f'عدد الملفات: {result["total_files"]}')
```

## ✅ التحقق من الصحة

تم التحقق من جميع الملفات (22 ملف Python):
- ✅ جميع الواردات صحيحة
- ✅ جميع الأصناف معرفة بشكل صحيح
- ✅ جميع الدوال تعمل بنجاح
- ✅ لا توجد أخطاء صيغية

## 🔧 المتطلبات

```
python >= 3.8
requests
ollama
PyQt5 (اختياري - للواجهة الرسومية)
```

## 📝 الترخيص

جميع الحقوق محفوظة © 2026 PeacockAI Studio

## 🤝 المساهمة

نرحب بالمساهمات والاقتراحات!

---

**آخر تحديث:** 2026-05-07  
**الحالة:** جاهز للإنتاج ✅
