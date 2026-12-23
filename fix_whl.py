import base64
import hashlib
import os
import zipfile

old_whl = "jupyterlab_snippets_zz-1.0.0-py3-none-any.whl"
new_whl = "jupyterlab_snippets_zz-1.0.0-py3-none-any-fixed.whl"
target_dist_info = "jupyterlab_snippets_zz-1.0.0.dist-info"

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
                new_name = target_dist_info + new_name[len(orig_dist_info):]

            if new_name.endswith("/METADATA"):
                lines = data.decode("utf-8").splitlines()
                lines = [
                    "Name: jupyterlab-snippets-zz" if line.startswith("Name:") else line
                    for line in lines
                ]
                data = ("\n".join(lines) + "\n").encode("utf-8")

            zout.writestr(new_name, data)
            digest = base64.urlsafe_b64encode(hashlib.sha256(data).digest()).rstrip(b"=").decode("ascii")
            records.append(f"{new_name},sha256={digest},{len(data)}")

        record_path = f"{target_dist_info}/RECORD"
        records.append(f"{record_path},,")
        zout.writestr(record_path, ("\n".join(records) + "\n").encode("utf-8"))

os.replace(new_whl, old_whl)
print(f"Sukses! Folder {orig_dist_info} -> {target_dist_info} & RECORD diperbarui.")
