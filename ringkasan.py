import glob, sys, xml.etree.ElementTree as ET

berkas = sorted(glob.glob(sys.argv[1] + "/*/*.xml"))
if not berkas:
    print("_Tidak ada laporan test._")
else:
    print("| Laporan | Test | Gagal | Error | Dilewati |")
    print("|---|---:|---:|---:|---:|")
    for f in berkas:
        root = ET.parse(f).getroot()
        s = root.find("testsuite")
        s = root if s is None else s
        print(f"| {f.split('/')[-2]} | {s.get('tests')} | "
              f"{s.get('failures')} | {s.get('errors')} | "
              f"{s.get('skipped')} |")

