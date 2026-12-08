# مكتبة beem_africa_python_sdk للغة APL

مكتبة beem_africa_sdk للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `beem_africa_sdk`.

## التثبيت

```
عمار مكتبة تحميل beem_africa_python_sdk
```

أو من داخل مشروعك:

```apl
استورد beem_africa_sdk
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `beem_africa_sdk`، فلازم تكون متسطبة:

```
pip install beem-africa-python-sdk
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 24، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيم_افريكا_سدك_سمس_SMS_ميكسين` | `beem_africa_sdk.sms.SMSMixin` | دالة |
| `بيم_افريكا_سدك_سمس_SMS_ميكسين_جلب_بالانك` | `beem_africa_sdk.sms.SMSMixin.get_balance` | دالة |
| `بيم_افريكا_سدك_سمس_SMS_ميكسين_جلب_ديليفيري_ريبورت` | `beem_africa_sdk.sms.SMSMixin.get_delivery_report` | دالة |
| `بيم_افريكا_سدك_سمس_SMS_ميكسين_سيند_سمس` | `beem_africa_sdk.sms.SMSMixin.send_sms` | دالة |
| `بيم_افريكا_سدك_كلينت_بيم_كلينت` | `beem_africa_sdk.client.BeemClient` | دالة |
| `بيم_افريكا_سدك_كلينت_بيم_كلينت_أضف_ابروفيد_سيندير` | `beem_africa_sdk.client.BeemClient.add_approved_sender` | دالة |
| `بيم_افريكا_سدك_كلينت_بيم_كلينت_أغلق` | `beem_africa_sdk.client.BeemClient.close` | دالة |
| `بيم_افريكا_سدك_كلينت_بيم_كلينت_جلب_ابروفيد_سينديرس` | `beem_africa_sdk.client.BeemClient.get_approved_senders` | دالة |
| `بيم_افريكا_سدك_كلينت_بيم_كلينت_ضبط_ابروفيد_سينديرس` | `beem_africa_sdk.client.BeemClient.set_approved_senders` | دالة |
| `بيم_افريكا_سدك_كلينت_بيم_كلينت_فاليدات_سيندير_يد` | `beem_africa_sdk.client.BeemClient.validate_sender_id` | دالة |
| `بيم_افريكا_سدك_كلينت_بيم_كلينت_هل_هيلثي` | `beem_africa_sdk.client.BeemClient.is_healthy` | دالة |
| `بيم_افريكا_سدك_كومبليت_بيم_كلينت` | `beem_africa_sdk.CompleteBeemClient` | دالة |
| `بيم_افريكا_سدك_وتب_OTP_ميكسين` | `beem_africa_sdk.otp.OTPMixin` | دالة |
| `بيم_افريكا_سدك_وتب_OTP_ميكسين_سيند_وتب` | `beem_africa_sdk.otp.OTPMixin.send_otp` | دالة |
| `بيم_افريكا_سدك_وتب_OTP_ميكسين_فيريفي_وتب` | `beem_africa_sdk.otp.OTPMixin.verify_otp` | دالة |
| `بيم_افريكا_سدك_يكسيبتيونس_بيم_API_خطأ` | `beem_africa_sdk.exceptions.BeemAPIError` | دالة |
| `بيم_افريكا_سدك_يكسيبتيونس_بيم_اوثينتيكاتيون_خطأ` | `beem_africa_sdk.exceptions.BeemAuthenticationError` | دالة |
| `بيم_افريكا_سدك_يكسيبتيونس_بيم_خطأ` | `beem_africa_sdk.exceptions.BeemError` | دالة |
| `بيم_افريكا_سدك_يكسيبتيونس_بيم_سيرفير_خطأ` | `beem_africa_sdk.exceptions.BeemServerError` | دالة |
| `بيم_افريكا_سدك_يكسيبتيونس_بيم_فاليداتيون_خطأ` | `beem_africa_sdk.exceptions.BeemValidationError` | دالة |
| `بيم_افريكا_سدك_يكسيبتيونس_بيم_كونيكتيون_خطأ` | `beem_africa_sdk.exceptions.BeemConnectionError` | دالة |
| `بيم_افريكا_سدك_يكسيبتيونس_بيم_معدل_حد_خطأ` | `beem_africa_sdk.exceptions.BeemRateLimitError` | دالة |
| `بيم_افريكا_سدك_يكسيبتيونس_بيم_ينسوفيسينت_بالانك_خطأ` | `beem_africa_sdk.exceptions.BeemInsufficientBalanceError` | دالة |
| `بيم_افريكا_سدك_يكسيبتيونس_بيم_ينفاليد_سيندير_خطأ` | `beem_africa_sdk.exceptions.BeemInvalidSenderError` | دالة |
