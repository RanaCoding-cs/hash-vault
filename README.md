# 🛡️ HashVault-Pro

**HashVault-Pro** হলো একটি হাই-পারফরম্যান্স কমান্ড-লাইন (CLI) হ্যাশ ক্র্যাকিং ও ওয়ালেট ইউটিলিটি। এটি কোনো এক্সটার্নাল ওয়ার্ডলিস্ট ফাইলের ওপর নির্ভর না করে সরাসরি প্রসেসরের সবকটি কোর (Multiprocessing) ব্যবহার করে ডায়নামিকভাবে পাসওয়ার্ড কম্বিনেশন তৈরি করে হ্যাশ ডিটেক্ট ও ক্র্যাক করতে পারে।

---

## ✨ প্রধান ফিচারসমূহ (Key Features)

* ⚡ **Multi-Core CPU Booster:** পাইথনের `multiprocessing` ইঞ্জিন ব্যবহার করে সিপিইউ-এর সব কোর একযোগে কাজ করে, যা কাজের গতি কয়েক গুণ বাড়িয়ে দেয়।
* 🔍 **Auto Hash Detection:** ইনপুট হ্যাশের দৈর্ঘ্য থেকে স্বয়ংক্রিয়ভাবে MD5, SHA-1, SHA-256, এবং SHA-512 ডিটেক্ট করে।
* 🎯 **Smart Charset Selector:** Numeric (0-9), Lowercase, Alphanumeric বা Custom ক্যারেক্টার সেট বেছে নেওয়ার সুবিধা।
* 🚀 **Real-Time Speedometer:** প্রতি সেকেন্ডে কত হ্যাশ প্রসেস হচ্ছে (`H/s`, `kH/s`, `MH/s`) তা দেখায়।
* 📁 **History Vault (JSON):** সফলভাবে ক্র্যাক হওয়া পাসওয়ার্ডগুলো তারিখ, সময়, হ্যাশ টাইপ ও স্পিডসহ `hash_history.json` ফাইলে সেভ থাকে।
* 📊 **Dual History View:** টেবিল/র-ভিউ (Raw View) অথবা ফরম্যাটেড JSON ভিউতে হিস্ট্রি দেখার অপশন।
* 📤 **Export Capabilities:** যেকোনো সময় হিস্ট্রি ফাইল `.csv` অথবা `.txt` ফরম্যাটে এক্সপোর্ট করার সুবিধা।
* 🎨 **ANSI Colored Box Banner:** ড্যাশবোর্ডে আকর্ষণীয় বর্ডার ফ্রেম ও কালারফুল টার্মিনাল ইন্টারফেস।

---

## 📸 স্ক্রিনশটসমূহ (Screenshots)

### ১. মূল ব্যানার
![Main Banner](images/demo.jpg)

### ২. হ্যাশ ক্র্যাকিং লাইব ডেমো


### ৩. ক্র্যাক করা হিস্ট্রি টেবিল


## 📂 প্রজেক্ট ফাইল স্ট্রাকচার (Project Structure)

```text
hash-vault/
├── hash_vault_pro_max.py # মূল পাইথন সোর্স কোড
├── hash_history.json     # ক্র্যাক হওয়া পাসওয়ার্ডের অটো-হিস্ট্রি ফাইল
├── cracked_hashes.csv    # এক্সপোর্ট করা CSV হিস্ট্রি রিপোর্ট
├── images/
└── README.md             # প্রজেক্ট ডকুমেন্টেশন ফাইল

⚙️ ইনস্টলেশন ও সেটআপ (Installation & Setup)
​১. টার্মিনাল / টার্মিক্সে প্রিপারেশন

# প্যাকেজ আপডেট ও পাইথন ইন্সটল
```pkg update && pkg upgrade -y
pkg install python nano -y
```
# প্রজেক্ট ফোল্ডার তৈরি ও প্রবেশ
```
cd hash-vault
```
## 🚀 কীভাবে ব্যবহার করবেন (Usage Guide)
- টুলটি রান করার জন্য টার্মিনালে কমান্ড দিন:
```
python hash_vault_pro_max.py
```
## 📋 মেনু অপশনসমূহ:
- **Detect & Crack Hash:** হ্যাশ ভ্যালু দিন, টুল নিজে থেকেই হ্যাশ মোড চিনে কাজ শুরু করবে।
- **Generate Hash from Text:** যেকোনো সাধারণ টেক্সটকে MD5, SHA1, SHA256 হ্যাশে রূপান্তর করুন।
- **View Cracked History:** সেভ থাকা সব হিস্ট্রি Table View বা JSON View-তে দেখুন।
- **Export History:** ক্র্যাক হিস্ট্রি CSV বা TXT ফাইল আকারে সেভ করুন।
- *Clear History Vault:* জমা হওয়া সব হিস্ট্রি একসাথে ডিলিট করুন।
- **Exit:** টুলটি বন্ধ করুন।

# ⚡ সমর্থিত হ্যাশ টাইপ (Supported Hashes)
```
Algorithm     Hex   LengthStatus
MD532       Chars✅  Supported
SHA-140     Chars✅  Supported
SHA-25664   Chars✅  Supported
SHA-512128  Chars✅  Supported
```
# ⚠️ ডিসক্লেইমার (Disclaimer)
​এই টুলটি শুধুমাত্র সাইবার সিকিউরিটি শিক্ষা, টেস্ট ল্যাব এবং নিজস্ব পাসওয়ার্ড সুরক্ষার উদ্দেশ্যে তৈরি করা হয়েছে। কোনো অনৈতিক বা বেআইনি কাজে ব্যবহারের জন্য ডেভেলপার দায়ী থাকবে না।
