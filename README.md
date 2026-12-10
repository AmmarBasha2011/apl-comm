# مكتبة comm للغة APL

مكتبة comm للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `comm`.

## التثبيت

```
عمار مكتبة تحميل comm
```

أو من داخل مشروعك:

```apl
استورد comm
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `comm`، فلازم تكون متسطبة:

```
pip install comm
```

## الكلمات اللي بتضيفها

**20 عنصراً عربياً** (الدوال: 20، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوم_أساس_كوم_أساس_كوم` | `comm.base_comm.BaseComm` | دالة |
| `كوم_أساس_كوم_أساس_كوم_أغلق` | `comm.base_comm.BaseComm.close` | دالة |
| `كوم_أساس_كوم_أساس_كوم_افتح` | `comm.base_comm.BaseComm.open` | دالة |
| `كوم_أساس_كوم_أساس_كوم_بوبليش_مسج` | `comm.base_comm.BaseComm.publish_msg` | دالة |
| `كوم_أساس_كوم_أساس_كوم_سيند` | `comm.base_comm.BaseComm.send` | دالة |
| `كوم_أساس_كوم_أساس_كوم_عند_أغلق` | `comm.base_comm.BaseComm.on_close` | دالة |
| `كوم_أساس_كوم_أساس_كوم_عند_مسج` | `comm.base_comm.BaseComm.on_msg` | دالة |
| `كوم_أساس_كوم_أساس_كوم_هاندل_أغلق` | `comm.base_comm.BaseComm.handle_close` | دالة |
| `كوم_أساس_كوم_أساس_كوم_هاندل_مسج` | `comm.base_comm.BaseComm.handle_msg` | دالة |
| `كوم_أساس_كوم_كوم_ماناجير` | `comm.base_comm.CommManager` | دالة |
| `كوم_أساس_كوم_كوم_ماناجير_جلب_كوم` | `comm.base_comm.CommManager.get_comm` | دالة |
| `كوم_أساس_كوم_كوم_ماناجير_ريجيستير_تارجيت` | `comm.base_comm.CommManager.register_target` | دالة |
| `كوم_أساس_كوم_كوم_ماناجير_ريجيستير_كوم` | `comm.base_comm.CommManager.register_comm` | دالة |
| `كوم_أساس_كوم_كوم_ماناجير_كوم_أغلق` | `comm.base_comm.CommManager.comm_close` | دالة |
| `كوم_أساس_كوم_كوم_ماناجير_كوم_افتح` | `comm.base_comm.CommManager.comm_open` | دالة |
| `كوم_أساس_كوم_كوم_ماناجير_كوم_مسج` | `comm.base_comm.CommManager.comm_msg` | دالة |
| `كوم_أساس_كوم_كوم_ماناجير_ونريجيستير_تارجيت` | `comm.base_comm.CommManager.unregister_target` | دالة |
| `كوم_أساس_كوم_كوم_ماناجير_ونريجيستير_كوم` | `comm.base_comm.CommManager.unregister_comm` | دالة |
| `كوم_دومي_كوم` | `comm.DummyComm` | دالة |
| `كوم_دومي_كوم_بوبليش_مسج` | `comm.DummyComm.publish_msg` | دالة |
