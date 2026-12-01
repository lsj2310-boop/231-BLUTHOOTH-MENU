from PIL import Image, ImageDraw
import struct,io
im=Image.new('RGBA',(256,256)); d=ImageDraw.Draw(im); d.rounded_rectangle((12,12,244,244),radius=54,fill='#0878df'); d.line([(127,46),(183,99),(76,180)],fill='white',width=17,joint='curve'); d.line([(76,76),(183,157),(127,210),(127,46)],fill='white',width=17,joint='curve'); im.save('Bluetooth.ico',sizes=[(16,16),(32,32),(48,48),(64,64),(256,256)])
b=open('Bluetooth.ico','rb').read(); n=struct.unpack_from('<H',b,4)[0]; out=bytearray(); group=bytearray(struct.pack('<HHH',0,1,n))
def res(t,i,data):
 h=struct.pack('<IIHHHHIHHII',len(data),32,65535,t,65535,i,0,0x1030,0,0,0); return h+data+b'\0'*((-len(data))%4)
out+=struct.pack('<IIHHHHIHHII',0,32,65535,0,65535,0,0,0,0,0,0)
for i in range(n):
 e=b[6+i*16:22+i*16]; size,off=struct.unpack_from('<II',e,8); out+=res(3,i+1,b[off:off+size]); group+=e[:12]+struct.pack('<H',i+1)
out+=res(14,1,group); open('icon.res','wb').write(out)
