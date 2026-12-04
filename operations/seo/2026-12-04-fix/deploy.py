import hashlib, os, pathlib, shutil, subprocess
p = pathlib.Path('/applis/wiki/www/extensions/Description2/includes/RemexDescriptionProvider.php')
staged = pathlib.Path('/home/ggallon/wiki-seo-20261204/RemexDescriptionProvider.fixed.php')
assert hashlib.sha256(p.read_bytes()).hexdigest() == '85a775a9817ca3aa9a41df8dbd9caf67fb728e165472b4f119b62b973e3ec529', 'Production changed; abort'
subprocess.run(['php', '-l', str(staged)], check=True)
subprocess.run(['php', '/home/ggallon/wiki-seo-20261204/test-description.php', str(staged)], check=True)
backup = pathlib.Path('/root/wiki-seo-20261204')
backup.mkdir(mode=0o700, exist_ok=True)
saved = backup / p.name
assert not saved.exists(), 'Backup already exists; abort'
shutil.copy2(p, saved)
stat = p.stat()
tmp = p.with_name(p.name + '.seo-tmp')
try:
    with tmp.open('xb') as f:
        f.write(staged.read_bytes())
    os.chmod(tmp, stat.st_mode & 0o777)
    os.chown(tmp, stat.st_uid, stat.st_gid)
    os.replace(tmp, p)
finally:
    if tmp.exists(): tmp.unlink()
print('Deployed; backup:', saved)
