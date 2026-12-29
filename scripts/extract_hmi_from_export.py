# extract_hmi_from_export.py
"""Extract CODESYS V3.5 Visualizations (screens, frames, dialogs, buttons, scripts, coordinates & PLC tags)
from a native CODESYS `.export` XML file into a lightweight JSON for CODESYS 2D Mapper.
"""
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

EXPORT_FILE = sys.argv[1] if len(sys.argv) > 1 else r"PLC_FURNACE.export"
OUTPUT_JSON = sys.argv[2] if len(sys.argv) > 2 else r"codesys_hmi_export.json"

VISU_GUIDS = {
    "f18bec89-d099-401c-9285-e685799ce812",
    "8e767b87-019b-423b-b3d8-30a512a571c5",
}
IGNORE_PRE = (
    "TL_", "SysGraphic", "_3S.", "System.", "VisuElems", "VisuInputs", "VisuNative",
    "VisuStruct", "VisuDialogs", "VisuFb", "Cmp", "Standard.", "IecVarAccess",
    "CoDeSys", "3S.", "http", "www.", "VISU_ST_",
)
VAR_RE = re.compile(r"\b([A-Za-z_][A-Za-z0-9_]*\.[A-Za-z_][A-Za-z0-9_.\[\]]*)\b")


def is_var(s: str) -> bool:
    if not s or len(s) > 140 or " " in s:
        return False
    if any(s.startswith(p) for p in IGNORE_PRE) or s.endswith(".h"):
        return False
    return bool(VAR_RE.fullmatch(s))


def argb_to_hex(val: str) -> str:
    try:
        n = int(val) & 0xFFFFFFFF
        return f"#{(n >> 16) & 255:02x}{(n >> 8) & 255:02x}{n & 255:02x}"
    except Exception:
        return ""


def first_color(val_el: ET.Element) -> str:
    for sub in val_el.iter():
        if sub.attrib.get("Name") == "Color" and sub.text and sub.text.strip().lstrip("-").isdigit():
            return argb_to_hex(sub.text.strip())
    return ""


def parse_visual_element(el: ET.Element, z_idx: int) -> dict:
    x = y = w = h = 0
    has_xy = False
    el_name = el_type = label = ref_frame = image_id = bg_col = bd_col = tx_col = ""
    actions, evars = [], set()

    for ch in el:
        cn = ch.attrib.get("Name", "")
        ct = (ch.text or "").strip()
        if cn == "VisualElementName" and ct:
            el_type = ct
        elif cn == "VisualElementTypeName" and ct and not el_type:
            el_type = ct

    for mlist in el.iter():
        if mlist.attrib.get("Name") == "VisualElemMemberList" and mlist.tag.endswith("List"):
            for prop in mlist:
                pid = ""
                val_el = None
                for pc in prop:
                    pn = pc.attrib.get("Name", "")
                    if pn == "Id" and pc.text:
                        pid = pc.text.strip()
                    elif pn == "Value":
                        val_el = pc
                if not pid or val_el is None:
                    continue
                vt = (val_el.text or "").strip()

                if pid == "1649127785" and vt.lstrip("-").isdigit():
                    x = int(vt); has_xy = True
                elif pid == "357335551" and vt.lstrip("-").isdigit():
                    y = int(vt); has_xy = True
                elif pid == "2422045748" and vt.lstrip("-").isdigit():
                    w = int(vt)
                elif pid == "2134141914" and vt.lstrip("-").isdigit():
                    h = int(vt)
                elif pid == "571893170" and vt:
                    el_name = vt
                elif pid == "390574330" and vt and not label:
                    label = vt[:60]
                elif pid == "2477733581" and is_var(vt):
                    evars.add(vt)
                elif pid == "1782330054" and vt:
                    image_id = vt
                elif pid == "2812299069":
                    bg_col = first_color(val_el) or bg_col
                elif pid == "494569607":
                    bd_col = first_color(val_el) or bd_col
                elif pid == "3729828405":
                    tx_col = first_color(val_el) or tx_col
                elif pid == "1999528970" and is_var(vt):
                    evars.add(vt)
                elif pid == "2455048015":
                    for fsub in val_el.iter():
                        fn = (fsub.attrib.get("Name") or "").lower()
                        ft = (fsub.text or "").strip()
                        if fn in ("visuname", "referencedvisualization", "name") and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]{1,80}", ft):
                            ref_frame = ft
                else:
                    for ssub in val_el.iter():
                        sn = (ssub.attrib.get("Name") or "").lower()
                        st = (ssub.text or "").strip()
                        if not st or len(st) > 300:
                            continue
                        if sn in ("visuname", "referencedvisualization", "framevisu") and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]{1,80}", st):
                            ref_frame = st
                        elif sn in ("bitmapid", "imageid", "staticimage") and not image_id:
                            image_id = st
                        for mv in VAR_RE.findall(st):
                            if is_var(mv):
                                evars.add(mv)

    for ch in el:
        if ch.attrib.get("Name") == "ConfiguredComplexInputs":
            for act_el in ch:
                for sub in act_el.iter():
                    sn = (sub.attrib.get("Name") or "").strip()
                    st = (sub.text or "").strip()
                    if not st or len(st) > 300:
                        continue
                    low = sn.lower()
                    if low in ("variable", "stcode", "visuname", "expression", "toggle", "tap", "writevariable", "sinputaction", "stexecute"):
                        if re.search(r"[A-Za-z_]", st) and not any(st.startswith(p) for p in IGNORE_PRE):
                            actions.append({"action": sn, "expr": st[:160]})
                    for mv in VAR_RE.findall(st):
                        if is_var(mv):
                            evars.add(mv)

    low_t = el_type.lower()
    kind = "FRAME" if ref_frame or "frame" in low_t else (
        "IMAGE" if image_id or "image" in low_t else (
            "BUTTON" if actions or "button" in low_t else (
                "ELLIPSE" if "ellipse" in low_t or "lamp" in low_t else (
                    "DISPLAY" if evars else ("TEXT" if label or "label" in low_t else "RECT")
                )
            )
        )
    )
    if w <= 0:
        w = 100 if kind != "FRAME" else 220
    if h <= 0:
        h = 28 if kind != "FRAME" else 90
    return {
        "type": kind,
        "name": el_name or el_type or kind,
        "label": label or ref_frame or el_name or (next(iter(evars), "")),
        "refFrame": ref_frame,
        "image": image_id,
        "bgColor": bg_col,
        "borderColor": bd_col,
        "textColor": tx_col,
        "x": max(0, x),
        "y": max(0, y),
        "z": z_idx,
        "w": w,
        "h": h,
        "hasXY": has_xy,
        "actions": actions[:12],
        "vars": sorted(evars)[:15],
    }


def main():
    screens, seen = [], set()
    print(f"Scanning {EXPORT_FILE} ...")
    for _, elem in ET.iterparse(EXPORT_FILE, events=("end",)):
        if elem.text and len(elem.text) > 10000:
            elem.text = ""
        meta = next((c for c in elem if c.attrib.get("Name") == "MetaObject"), None)
        obj = next((c for c in elem if c.attrib.get("Name") == "Object"), None)
        if meta is not None and obj is not None:
            name = next((c.text.strip() for c in meta if c.attrib.get("Name") == "Name" and c.text), "")
            guid = next((c.text.strip().lower().strip("{}") for c in meta if c.attrib.get("Name") == "TypeGuid" and c.text), "")
            is_visu = (guid in VISU_GUIDS) or any(
                s.attrib.get("Name") in ("VisualElementList", "VisualElemList") for s in obj.iter()
            )
            if is_visu and name and name not in seen:
                seen.add(name)
                elems, frames, btns, disps, bvars = [], set(), [], [], set()
                for sub in obj.iter():
                    if sub.attrib.get("Name") == "VisualElementList" and sub.tag.endswith("List"):
                        for z_i, item in enumerate(list(sub)[:350]):
                            pe = parse_visual_element(item, z_i)
                            elems.append(pe)
                            if pe["refFrame"] and pe["refFrame"] != name:
                                frames.add(pe["refFrame"])
                            btns.extend(pe["actions"])
                            for v in pe["vars"]:
                                bvars.add(v)
                                disps.append({"prop": pe["type"], "expr": v})
                        break

                bg_img, bg_scr_col, is_dialog = "", "", False
                for sub in obj.iter():
                    sn = (sub.attrib.get("Name") or "").lower()
                    st = (sub.text or "").strip()
                    if sn == "isdialog" and st.lower() == "true":
                        is_dialog = True
                    elif sn == "background":
                        for bsub in sub.iter():
                            bn = (bsub.attrib.get("Name") or "").lower()
                            bt = (bsub.text or "").strip()
                            if bn in ("bitmapid", "imageid", "staticimage", "imagename") and bt and not bg_img:
                                bg_img = bt
                            elif bn == "color" and bt.lstrip("-").isdigit() and not bg_scr_col:
                                bg_scr_col = argb_to_hex(bt)

                screens.append({
                    "name": name,
                    "kind": "WEBVISU",
                    "screenRole": "DIALOG" if is_dialog else "MAIN",
                    "bgImage": bg_img,
                    "bgColor": bg_scr_col,
                    "frames": sorted(frames),
                    "buttons": btns[:150],
                    "displays": disps[:150],
                    "boundVars": sorted(bvars)[:250],
                    "elements": elems[:320],
                })
                xy_cnt = sum(1 for e in elems if e["hasXY"])
                img_cnt = sum(1 for e in elems if e["image"])
                print(f"  + {name}: {len(elems)} elem ({xy_cnt} X/Y, {img_cnt} img, {len(frames)} frames)")
            elem.clear()

    Path(OUTPUT_JSON).write_text(json.dumps({"screens": screens}, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Done! Exported {len(screens)} HMI screens -> {OUTPUT_JSON}")


if __name__ == "__main__":
    main()
