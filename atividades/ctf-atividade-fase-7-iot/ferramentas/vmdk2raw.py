import struct, sys
src, dst = sys.argv[1], sys.argv[2]
f = open(src,'rb'); data=f.read(); f.close()
magic, version, flags = struct.unpack_from('<III', data, 0)
assert magic == 0x564d444b, hex(magic)
capacity, grainSize, descOff, descSize = struct.unpack_from('<QQQQ', data, 12)
numGTEsPerGT, = struct.unpack_from('<I', data, 44)
rgdOff, gdOff, overHead = struct.unpack_from('<QQQ', data, 48)
SECT=512
print("capacity(sect)",capacity,"grainSize(sect)",grainSize,"GTEsPerGT",numGTEsPerGT,"gdOff",gdOff)
grainBytes = grainSize*SECT
total_bytes = capacity*SECT
out = bytearray(total_bytes)
# grain directory
numGrains = (capacity + grainSize - 1)//grainSize
numGT = (numGrains + numGTEsPerGT -1)//numGTEsPerGT
gd = struct.unpack_from('<%dI'%numGT, data, gdOff*SECT)
written=0
for gt_i,gt_sect in enumerate(gd):
    if gt_sect==0: continue
    gtes = struct.unpack_from('<%dI'%numGTEsPerGT, data, gt_sect*SECT)
    for e_i,grain_sect in enumerate(gtes):
        if grain_sect==0: continue
        grain_idx = gt_i*numGTEsPerGT + e_i
        off = grain_idx*grainBytes
        chunk = data[grain_sect*SECT: grain_sect*SECT+grainBytes]
        out[off:off+len(chunk)]=chunk
        written+=1
open(dst,'wb').write(out)
print("grains written",written,"raw size",len(out))
