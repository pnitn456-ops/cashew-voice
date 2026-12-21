"""Thêm bản mới vào đầu danh sách versions của nguồn AltStore."""
import datetime, json, os, plistlib, sys

src, info_path, ipa, url, icon, notes = sys.argv[1:7]
notes = notes.strip().splitlines()[0] if notes.strip() else 'Bản mới'
info = plistlib.load(open(info_path, 'rb'))
privacy = {k: v for k, v in info.items() if k.endswith('UsageDescription')}

data = json.load(open(src)) if os.path.exists(src) else {}
data.setdefault('name', 'Cashew của Thong')
data.setdefault('subtitle', 'Chi tiêu + lịch hẹn bằng giọng nói')
data.setdefault('tintColor', '#7EB6E8')
data.setdefault('news', [])
apps = data.setdefault('apps', [])
if not apps:
    apps.append({})
app = apps[0]
app.update({
    'name': 'Cashew',
    'bundleIdentifier': info['CFBundleIdentifier'],
    'developerName': 'Thong',
    'subtitle': 'Nói để ghi chi tiêu và lịch hẹn',
    'localizedDescription': 'Cashew (mã nguồn mở, GPL-3) thêm nút micro: nói chi tiêu hoặc lịch hẹn, app tự ghi.',
    'iconURL': icon,
    'tintColor': '#7EB6E8',
    'category': 'utilities',
    'appPermissions': {'entitlements': [], 'privacy': privacy},
})
v = {
    'version': info['CFBundleShortVersionString'],
    'buildVersion': info['CFBundleVersion'],
    'date': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    'localizedDescription': notes,
    'downloadURL': url,
    'size': os.path.getsize(ipa),
    'minOSVersion': info.get('MinimumOSVersion', '13.0'),
}
versions = [x for x in app.get('versions', []) if x.get('buildVersion') != v['buildVersion']]
app['versions'] = ([v] + versions)[:5]
json.dump(data, open(src, 'w'), ensure_ascii=False, indent=2)
print(json.dumps(v, ensure_ascii=False))
