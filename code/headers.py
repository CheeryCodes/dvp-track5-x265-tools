# ---------------------------------------------------------------
# Bytes of SEI messages in a bitstream. x265 writes one SEI with its
# version and full option list (about 2.3 kB) into every stream; HM and
# VVenC write little or none. Used only for a check: the reported bit
# rates count the whole bitstream, as usual.
#   size with SEI - size after FFmpeg's filter_units removes the SEI NAL units
#   HEVC: NAL types 39, 40 (prefix, suffix SEI); VVC: 23, 24
# ---------------------------------------------------------------
import os, subprocess

SEI_TYPES = {'.hevc': '39|40', '.266': '23|24'}

def sei_bytes(path, work='/tmp'):
    ext = os.path.splitext(path)[1]
    if ext not in SEI_TYPES:
        return 0
    fmt = {'.hevc': 'hevc', '.266': 'vvc'}[ext]
    out = os.path.join(work, 'nosei' + ext)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', path, '-c', 'copy',
                    '-bsf:v', f'filter_units=remove_types={SEI_TYPES[ext]}', '-f', fmt, out], check=True)
    n = os.path.getsize(path) - os.path.getsize(out)
    os.remove(out)
    return n

def same_pictures(a, b, work='/tmp'):
    """True if two HEVC or VVC bitstreams are identical once their SEI messages are removed."""
    import hashlib
    sums = []
    for i, p in enumerate((a, b)):
        ext = os.path.splitext(p)[1]
        fmt = {'.hevc': 'hevc', '.266': 'vvc'}[ext]
        out = os.path.join(work, f'cmp{i}{ext}')
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', p, '-c', 'copy',
                        '-bsf:v', f'filter_units=remove_types={SEI_TYPES[ext]}', '-f', fmt, out], check=True)
        sums.append(hashlib.md5(open(out, 'rb').read()).hexdigest()); os.remove(out)
    return sums[0] == sums[1]
