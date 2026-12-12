import tarfile
p=r'C:\AURA\research files\phase19-delivery\artifacts\debian13-arm64-configured.tar.xz'
with tarfile.open(p,'r:xz') as t:
 for m in t.getmembers():
  n=m.name.lstrip('./')
  if 'socket-activate' in n or n in ('dev','dev/null','dev/zero','dev/tty','dev/console','dev/urandom','dev/random'):
   print(n,'type='+repr(m.type),'mode='+oct(m.mode),'major='+str(m.devmajor),'minor='+str(m.devminor),'target='+m.linkname)
