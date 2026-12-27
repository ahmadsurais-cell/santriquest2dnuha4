# SantriQuest2D v8.4 -> v8.5
# - slot simpanan 3 -> 7 (kunci simpanan slot 1-3 tetap, jadi cerita lama tetap terbaca)
# - daftar slot di layar judul bisa digulir supaya tetap muat di layar HP
# Pakai: python3 tools/v85/patch85.py index.html
import sys
p = sys.argv[1]
h = open(p, encoding='utf-8').read()
if 'JML_SLOT' in h:
    print('sudah ditambal'); sys.exit()

def ganti(a, b, n=1):
    global h
    assert h.count(a) == n, (a[:90], h.count(a))
    h = h.replace(a, b)

# ---------- 7 slot ----------
ganti("const SLOT_KEYS = [SAVE_KEY, SAVE_KEY + '_s2', SAVE_KEY + '_s3'], SLOT_OPT",
      "// Slot 1 memakai SAVE_KEY, slot berikutnya SAVE_KEY + '_s2' dan seterusnya. Jangan diubah: simpanan lama memakai kunci ini.\n"
      "const JML_SLOT = 7, SLOTS = Array.from({ length: JML_SLOT }, (_, i) => i);\n"
      "const SLOT_KEYS = SLOTS.map(i => i ? SAVE_KEY + '_s' + (i + 1) : SAVE_KEY), SLOT_OPT")
ganti("localStorage.getItem(SLOT_OPT), 10) || 0, 0, 2);", "localStorage.getItem(SLOT_OPT), 10) || 0, 0, JML_SLOT - 1);")
ganti("const slots = [0, 1, 2].map(readSlot)", "const slots = SLOTS.map(readSlot)")
ganti("[0, 1, 2].find(", "SLOTS.find(", 2)
ganti("'Pilih slot (3 slot, tiap slot satu cerita). Tekan slot terpilih sekali lagi untuk melanjutkan.'",
      "`Pilih slot (${JML_SLOT} slot, geser untuk melihat semua). Tekan slot terpilih sekali lagi untuk melanjutkan.`")

# ---------- daftar slot bisa digulir, posisi gulir dipertahankan saat digambar ulang ----------
ganti("  const box = $('tContinue'); box.innerHTML = '';\n",
      "  const box = $('tContinue'), lama = box.querySelector('.slotList'), gulir = lama ? lama.scrollTop : 0; box.innerHTML = '';\n")
ganti("  [0, 1, 2].forEach(i => {\n", "  const daftar = document.createElement('div'); daftar.className = 'slotList'; box.appendChild(daftar);\n  SLOTS.forEach(i => {\n")
ganti("row.className = 'slotRow'; box.appendChild(row);", "row.className = 'slotRow'; daftar.appendChild(row);")
ganti("  box.classList.remove('hidden');\n",
      "  box.classList.remove('hidden');\n"
      "  { const r = daftar.children[tSlot], atas = r.offsetTop - daftar.offsetTop; daftar.scrollTop = clamp(gulir, atas + r.offsetHeight + 4 - daftar.clientHeight, Math.max(0, atas - 4)); }\n")
ganti(".slotRow{display:flex;gap:6px}\n",
      ".slotRow{display:flex;gap:6px}\n"
      ".slotList{display:flex;flex-direction:column;gap:6px;max-height:clamp(118px,34vh,300px);overflow-y:auto;padding:4px;margin:0 -4px;-webkit-overflow-scrolling:touch;overscroll-behavior:contain;touch-action:pan-y;scrollbar-width:thin;scrollbar-color:#d9b44a transparent}\n"
      ".slotList .slotRow{flex:none}\n")
ganti("  navSel = (i + bs.length) % bs.length; applyNav(); Snd.sfx('blip');\n",
      "  navSel = (i + bs.length) % bs.length; applyNav(); Snd.sfx('blip');\n"
      "  if (mode === 'title') try { bs[navSel].scrollIntoView({ block: 'nearest' }); } catch (e) { }\n")

# ---------- versi ----------
ganti("SMP-SMA NURUL HAYAH 4 · v8.4</div>", "SMP-SMA NURUL HAYAH 4 · v8.5</div>")
ganti("unduh/SantriQuest2D_v8.4.apk", "unduh/SantriQuest2D_v8.5.apk")
open(p, 'w', encoding='utf-8').write(h)
print('v8.5 selesai')
