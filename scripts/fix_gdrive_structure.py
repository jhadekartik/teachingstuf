#!/usr/bin/env python3
"""
Fix Google Drive Structure:
1. Moves files out of root stray folders into Teaching Videos/Class 9/Maths/Ch 7/
2. Moves files out of root 'Class 9 Maths' into Teaching Videos/Class 9/Maths/
3. Deletes empty stray root folders
4. Renames all 'final.mp4' to descriptive filenames based on parent folder hierarchy
5. Flattens out redundant 'Part_X' subfolders inside chapter directories
"""

import sys
import re
from pathlib import Path

ROOT = Path("/Users/jhadekartik/Downloads/animationonpeaks")
sys.path.insert(0, str(ROOT / "scripts"))
from gdrive_upload import get_service

svc = get_service()

def list_children(parent_id):
    res = svc.files().list(
        q=f"'{parent_id}' in parents and trashed = false",
        fields="files(id, name, mimeType, parents)",
        pageSize=100
    ).execute()
    return res.get("files", [])

def get_or_create_folder(name, parent_id):
    q = f"name = '{name}' and '{parent_id}' in parents and mimeType = 'application/vnd.google-apps.folder' and trashed = false"
    res = svc.files().list(q=q, fields="files(id, name)").execute().get("files", [])
    if res:
        return res[0]["id"]
    meta = {"name": name, "mimeType": "application/vnd.google-apps.folder", "parents": [parent_id]}
    f = svc.files().create(body=meta, fields="id").execute()
    return f["id"]

def move_file(file_id, new_parent_id, old_parent_id, new_name=None):
    body = {}
    if new_name:
        body["name"] = new_name
    svc.files().update(
        fileId=file_id,
        addParents=new_parent_id,
        removeParents=old_parent_id,
        body=body,
        fields="id, name, parents"
    ).execute()

def delete_item(item_id):
    try:
        svc.files().delete(fileId=item_id).execute()
    except Exception as e:
        print(f"Error deleting {item_id}: {e}")

def main():
    print("=== STEP 1: CLEANING ROOT OF GOOGLE DRIVE ===")
    root_items = svc.files().list(
        q="'root' in parents and trashed = false",
        fields="files(id, name, mimeType)"
    ).execute().get("files", [])

    tv_id = None
    for item in root_items:
        if item["name"] == "Teaching Videos" and item["mimeType"] == "application/vnd.google-apps.folder":
            tv_id = item["id"]
            break

    if not tv_id:
        print("ERROR: Teaching Videos folder not found!")
        return

    c9_id = get_or_create_folder("Class 9", tv_id)
    c9_maths_id = get_or_create_folder("Maths", c9_id)
    c9_ch7_id = get_or_create_folder("Ch 7 - Probability", c9_maths_id)

    for item in root_items:
        name = item["name"]
        fid = item["id"]
        # Handle stray Maths9 Ch7 folders
        m = re.match(r"Maths9_Ch7_Part(\d+)_(.*)\.mp4", name)
        if m and item["mimeType"] == "application/vnd.google-apps.folder":
            pnum = m.group(1)
            desc = m.group(2)
            children = list_children(fid)
            for ch in children:
                target_name = f"Class9_Maths_Ch7_Part{pnum}_{desc}_1080p.mp4" if ch["name"] == "final.mp4" else ch["name"]
                move_file(ch["id"], c9_ch7_id, fid, target_name)
                print(f"  Moved {ch['name']} -> Ch 7 as {target_name}")
            delete_item(fid)
            print(f"  Deleted root stray folder: {name}")

        # Handle stray 'Class 9 Maths' folder
        elif name == "Class 9 Maths" and item["mimeType"] == "application/vnd.google-apps.folder":
            children = list_children(fid)
            for ch in children:
                if ch["mimeType"] == "application/vnd.google-apps.folder":
                    move_file(ch["id"], c9_maths_id, fid)
                    print(f"  Moved folder {ch['name']} into Teaching Videos/Class 9/Maths")
                else:
                    move_file(ch["id"], c9_maths_id, fid)
                    print(f"  Moved file {ch['name']} into Teaching Videos/Class 9/Maths")
            delete_item(fid)
            print(f"  Deleted root duplicate folder: {name}")

    print("\n=== STEP 2: RENAMING ALL 'final.mp4' & FLATTENING NESTED Part_X FOLDERS IN CLASS 7 ===")
    c7_id = get_or_create_folder("Class 7", tv_id)
    # Check Class 7 structure
    for c7_sub in list_children(c7_id):
        # e.g., 'Maths' or direct chapters
        if c7_sub["name"] == "Maths":
            maths_children = list_children(c7_sub["id"])
            for gp in maths_children:
                gp_children = list_children(gp["id"])
                for ch_folder in gp_children:
                    ch_name = ch_folder["name"] # e.g. 'Ch 3 - A Peek Beyond the Point'
                    m_ch = re.search(r"Ch (\d+)", ch_name)
                    ch_num = m_ch.group(1) if m_ch else "X"
                    
                    # Inside ch_folder, look for Long_1080p or Part_X
                    for sub in list_children(ch_folder["id"]):
                        if sub["name"] == "Long_1080p":
                            for part_f in list_children(sub["id"]):
                                if "Part_" in part_f["name"]:
                                    m_p = re.search(r"Part_(\d+)", part_f["name"])
                                    pnum = m_p.group(1) if m_p else "1"
                                    for vid in list_children(part_f["id"]):
                                        if vid["name"] == "final.mp4":
                                            new_name = f"Class7_Maths_Ch{ch_num}_Part{pnum}_1080p.mp4"
                                            move_file(vid["id"], ch_folder["id"], part_f["id"], new_name)
                                            print(f"  Promoted & Renamed: {vid['name']} -> {ch_name}/{new_name}")
                                        else:
                                            move_file(vid["id"], ch_folder["id"], part_f["id"])
                                    delete_item(part_f["id"])
                            delete_item(sub["id"])

    print("\nGoogle Drive reorganization completed successfully!")

if __name__ == "__main__":
    main()
