<div align="center">

<img src="https://raw.githubusercontent.com/sultan-language/sultanc-vscode/main/icons/sultanc-logo.svg" alt="SultanC" width="80">

# فصل أسطر يونيكود

**المواضع التي يجوز أن ينتهي السطر عندها**

<img src="https://img.shields.io/badge/license-MIT%20and%20Unicode--3.0-blue" alt="MIT and Unicode-3.0">

**العربية** · [English](docs/en/README.md)

</div>

<div dir="rtl">

لا يكسر السطر عند المسافات وحدها: علامات الترقيم تبقى مع كلماتها، والأرقام لا تنقسم، والكتابة الصينية تنكسر بين محارفها. وهذه الحزمة تجد كل موضع يجوز أن ينتهي السطر عنده أو يجب. والبيانات من يونيكود 18.0.

## الميزات

- لكل محرف: كسر ممنوع أو مسموح أو إلزامي بعده
- نهايات الأسطر بكل صورها
- اجتياز كل حالات ملف الاختبار الرسمي ليونيكود

## التثبيت

باستعمال [سوباكس](https://github.com/sultan-language/supax)، من دليل المشروع:

<div dir="ltr">

```sh
supax add unicode_linebreak
```

</div>

## الوحدات

| الوحدة | الاسم الإنجليزي | المحتوى |
|---|---|---|
| `فصل_أسطر_يونيكود` | `unicode_linebreak` | مواضع كسر الأسطر |

## ملاحظات

- التايلندية وما يشبهها تحتاج معجما لتنكسر بين كلماتها، وهو ليس في الحزمة.

## الترخيص

الشيفرة برخصة [MIT](LICENSE)، والجداول وملفات الاختبار من يونيكود برخصة [Unicode-3.0](LICENSE-UNICODE).

</div>
