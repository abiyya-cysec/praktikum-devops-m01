import glob, sys, xml.etree.ElementTree as ET

berkas = sorted(glob.glob(sys.argv[1] + "/*/laporan-*.xml"))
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


cov = sorted(glob.glob(sys.argv[1] + "/*/coverage.xml"))
if cov:
    print("\n| Coverage | Baris | Branch |")
    print("|---|---:|---:|")
    for f in cov:
        root = ET.parse(f).getroot()
        baris = float(root.get("line-rate")) * 100
        cabang = float(root.get("branch-rate")) * 100
        print(f"| {f.split('/')[-2]} | {baris:.1f}% | {cabang:.1f}% |")
