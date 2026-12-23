import base64
import hashlib
import os
import zipfile

old_whl = "jupyterlab_snippets_zz-1.0.0-py3-none-any.whl"  # Sesuaikan dengan nama file .whl Anda saat ini
new_version = "1.0.1"  # Naikkan versi (misal 0.1.1 atau 1.0.1)
new_whl = f"jupyterlab_snippets_zz-{new_version}-py3-none-any.whl"
new_dist_info = f"jupyterlab_snippets_zz-{new_version}.dist-info"

with open("README.md", "r", encoding="utf-8") as f:
    readme_text = f.read()

with zipfile.ZipFile(old_whl, "r") as zin:
    orig_dist_info = next(
        name.split("/")[0] for name in zin.namelist() if ".dist-info/" in name
    )
    records = []

    with zipfile.ZipFile(new_whl, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            if item.filename.endswith("/RECORD"):
                continue

            data = zin.read(item.filename)
            new_name = item.filename
            if new_name.startswith(orig_dist_info + "/"):
                new_name = new_dist_info + new_name[len(orig_dist_info):]

            if new_name.endswith("/METADATA"):
                # Ambil bagian header saja (sebelum baris kosong pertama)
                header_part = data.decode("utf-8").split("\n\n")[0]
                header_lines = []
                has_content_type = False
                for line in header_part.splitlines():
                    if line.startswith("Name:"):
                        header_lines.append("Name: jupyterlab-snippets-zz")
                    elif line.startswith("Version:"):
                        header_lines.append(f"Version: {new_version}")
                    elif line.startswith("Description-Content-Type:"):
                        header_lines.append("Description-Content-Type: text/markdown")
                        has_content_type = True
                    else:
                        header_lines.append(line)

                if not has_content_type:
                    header_lines.append("Description-Content-Type: text/markdown")

                # Gabungkan header metadata + isi README.md
                full_metadata = "\n".join(header_lines) + "\n\n" + readme_text + "\n"
                data = full_metadata.encode("utf-8")

            zout.writestr(new_name, data)
            digest = base64.urlsafe_b64encode(hashlib.sha256(data).digest()).rstrip(b"=").decode("ascii")
            records.append(f"{new_name},sha256={digest},{len(data)}")

        record_path = f"{new_dist_info}/RECORD"
        records.append(f"{record_path},,")
        zout.writestr(record_path, ("\n".join(records) + "\n").encode("utf-8"))

print(f"Selesai! File baru siap di-upload: {new_whl}")
