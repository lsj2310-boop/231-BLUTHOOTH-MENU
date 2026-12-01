import struct
from pathlib import Path
p=lambda s:s.encode('utf-16le')+b'\0\0'
def pad(b):return b+b'\0'*((-len(b))%4)
def block(k,v=b'',children=(),typ=0,vl=None):
 b=pad(b'\0'*6+p(k))+v
 for c in children:b=pad(b)+c
 return struct.pack('<HHH',len(b),len(v) if vl is None else vl,typ)+b[6:]
def st(k,v):return block(k,p(v),typ=1,vl=len(p(v))//2)
strings={'CompanyName':'LEE SANGIL','FileDescription':'231 블루투스 메뉴','FileVersion':'1.0.0.0','InternalName':'231BluetoothMenu','LegalCopyright':'Copyright © 2026 LEE SANGIL','OriginalFilename':'231_Bluetooth_Menu.exe','ProductName':'231 블루투스 메뉴','ProductVersion':'1.0.0.0'}
s=block('StringFileInfo',children=[block('040904B0',children=[st(k,v) for k,v in strings.items()],typ=1)],typ=1)
t=block('VarFileInfo',children=[block('Translation',struct.pack('<HH',0x409,1200))],typ=1)
f=struct.pack('<13I',0xFEEF04BD,0x10000,0x10000,0,0x10000,0,0x3f,0,0x40004,1,0,0,0)
v=block('VS_VERSION_INFO',f,[s,t]); h=struct.pack('<IIHHHHIHHII',len(v),32,65535,16,65535,1,0,0x1030,0x409,0,0)
Path('combined.res').write_bytes(Path('icon.res').read_bytes()+h+pad(v))
