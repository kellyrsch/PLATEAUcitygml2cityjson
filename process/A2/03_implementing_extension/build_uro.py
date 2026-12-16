#!/usr/bin/env python3
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
import xml.etree.ElementTree as ET

import yaml
import jsonschema
from jsonschema import Draft7Validator

ROOT = Path(__file__).resolve().parent
DEFAULT_EXCEL = Path(
    "/mnt/c/Users/Kelly/Documents/Geomatics/MSc_Thesis/A2_Midterm/01_analysing_attributes/"
    "PLATEAU ADE Attribute Analysis.xlsx"
)
DEFAULT_TRANSLATIONS = ROOT / "translations" / "uro_label_translations.yaml"
DEFAULT_SCHEMA = ROOT / "schema" / "uro_config.schema.yaml"
STANDARD_CODELISTS = ROOT / "translations" / "standard_codelists.yaml"
DEFAULT_DATASETS_DIR = ROOT / "datasets"
OLD_MAPPING_RULES = ROOT.parent / "02_mapping_ADE" / "uro_mapping_rules.yaml"
TRANSLATIONS_MD = ROOT.parent / "02_mapping_ADE" / "PLATEAU_codelist_translations.md"
RAW_BASE_URL = (
    "https://raw.githubusercontent.com/kellyrsch/PLATEAUcitygml2cityjson/"
    "main/process/A2/03_implementing_extension"
)
CONFIG_VERSION = "0.1.0"
EXTENSION_VERSION = "0.1.0"

RISK_PARENTS = [
    "RiverFloodingRiskAttribute",
    "TsunamiRiskAttribute",
    "HighTideRiskAttribute",
    "InlandFloodingRiskAttribute",
    "ReservoirFloodingRiskAttribute",
    "LandSlideRiskAttribute",
]
FLOOD_PARENTS = [
    "RiverFloodingRiskAttribute",
    "TsunamiRiskAttribute",
    "HighTideRiskAttribute",
    "InlandFloodingRiskAttribute",
    "ReservoirFloodingRiskAttribute",
]

GML = "{http://www.opengis.net/gml}"
XLINK_HREF = "{http://www.w3.org/1999/xlink}href"
GML_ID = "{http://www.opengis.net/gml}id"

KEY_DEP_RE = re.compile(r"^KeyValuePairAttribute_key.*\.xml$")
KEY_DEP_TRUE_RE = re.compile(r"^KeyValuePairAttribute_key\d+\.xml$")

GROUP_ORDER = [
    "buildingIDAttribute",
    "buildingDetailAttribute",
    "largeCustomerFacilityAttribute",
    "dataQualityAttribute",
    "disasterRiskAttribute",
    "keyValuePairAttribute",
]


def bare(name):
    return name.split(":")[-1] if name else name


def parse_type_mult(text):
    text = (text or "").strip()
    m = re.match(r"^(.*?)\s*\[([^\]]+)\]\s*$", text)
    if m:
        return m.group(1).strip(), m.group(2).strip()
    return text, "0..1"


def load_excel_rows(path):
    z = zipfile.ZipFile(path)
    ns = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    shared = [
        "".join(t.text or "" for t in si.iter(ns + "t"))
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall(ns + "si")
    ]
    root = ET.fromstring(z.read("xl/worksheets/sheet2.xml"))

    def colnum(ref):
        s = re.match(r"([A-Z]+)", ref).group(1)
        n = 0
        for c in s:
            n = n * 26 + (ord(c) - 64)
        return n

    rows = {}
    for row in root.iter(ns + "row"):
        r = int(row.get("r"))
        d = {}
        for c in row:
            ref = c.get("r")
            t = c.get("t")
            v = c.find(ns + "v")
            val = None
            if v is not None:
                val = shared[int(v.text)] if t == "s" else v.text
            if ref:
                d[colnum(ref)] = val
        rows[r] = d

    def cell(r, c):
        return (rows.get(r, {}).get(c) or "").strip()

    out = []
    for r in sorted(rows):
        if r < 3:
            continue
        parent = cell(r, 6)
        prop = cell(r, 7)
        if not parent or not prop:
            continue
        xsd, mult = parse_type_mult(cell(r, 8))
        out.append(
            {
                "parent": parent,
                "prop": prop,
                "parent_bare": bare(parent),
                "prop_bare": bare(prop),
                "xsdType": xsd,
                "multiplicity": mult,
                "uom": cell(r, 9),
                "definition": cell(r, 10),
                "include": cell(r, 11),
                "codelist_raw": cell(r, 13),
            }
        )
    return out


def selected_rows(rows):
    return [row for row in rows if row["include"] == "Yes"]


def group_for(parent_bare):
    if parent_bare == "BuildingIDAttribute":
        return "buildingIDAttribute"
    if parent_bare == "BuildingDetailAttribute":
        return "buildingDetailAttribute"
    if parent_bare == "LargeCustomerFacilityAttribute":
        return "largeCustomerFacilityAttribute"
    if parent_bare in ("DataQualityAttribute", "PublicSurveyDataQualityAttribute"):
        return "dataQualityAttribute"
    if parent_bare == "KeyValuePairAttribute":
        return "keyValuePairAttribute"
    if parent_bare in RISK_PARENTS or parent_bare == "FloodingRiskAttribute":
        return "disasterRiskAttribute"
    raise ValueError("unknown parent " + parent_bare)


def target_attribute_for(parent_bare):
    mapping = {
        "BuildingIDAttribute": "+uro-buildingIDAttribute",
        "BuildingDetailAttribute": "+uro-buildingDetailAttribute",
        "LargeCustomerFacilityAttribute": "+uro-largeCustomerFacilityAttribute",
        "DataQualityAttribute": "+uro-bldgDataQualityAttribute",
        "PublicSurveyDataQualityAttribute": "+uro-bldgDataQualityAttribute",
        "KeyValuePairAttribute": "+uro-bldgKeyValuePairAttribute",
    }
    if parent_bare in mapping:
        return mapping[parent_bare]
    if parent_bare in RISK_PARENTS or parent_bare == "FloodingRiskAttribute":
        return "+uro-bldgDisasterRiskAttribute"
    raise ValueError("unknown parent " + parent_bare)


def target_property_for(parent_bare, prop_bare):
    if parent_bare in (
        "BuildingIDAttribute",
        "BuildingDetailAttribute",
        "LargeCustomerFacilityAttribute",
    ):
        return "uro-" + prop_bare
    if parent_bare == "DataQualityAttribute":
        return prop_bare
    if parent_bare == "PublicSurveyDataQualityAttribute":
        return "publicSurveyDataQualityAttribute/" + prop_bare
    if parent_bare == "KeyValuePairAttribute":
        return prop_bare
    if parent_bare in RISK_PARENTS:
        return parent_bare + "/" + prop_bare
    if parent_bare == "FloodingRiskAttribute":
        return "depth"
    raise ValueError("unknown parent " + parent_bare)


def json_type_from_xsd(xsd):
    mapping = {
        "gml:CodeType": "label",
        "gml:MeasureType": "measure",
        "gml:LengthType": "measure",
        "xs:double": "percentage",
        "xs:gYear": "integer",
        "xs:integer": "integer",
        "xs:boolean": "boolean",
        "xs:string": "string",
        "xs:date": "string",
        "uro:PublicSurveyDataQualityAttribute": "object",
    }
    if xsd not in mapping:
        raise ValueError("unknown xsd type " + xsd)
    return mapping[xsd]


def normalize_codelist(prop_bare, raw):
    if not raw:
        return None
    s = raw.replace("????", "").replace("?", "").strip()
    if not s:
        return None
    if "[000]" in s:
        return "key-dependent"
    if prop_bare.startswith("geometrySrcDescLod"):
        return "DataQualityAttribute_geometrySrcDesc.xml"
    if prop_bare == "buildingStructureOrgType":
        return "BuildingDetailAttribute_buildingStructureOrgType.xml"
    return s


def make_specs(rows):
    normal = []
    flood = []
    for row in rows:
        p = row["parent_bare"]
        q = row["prop_bare"]
        if p == "DataQualityAttribute" and q == "publicSurveyDataQualityAttribute":
            continue
        if p == "FloodingRiskAttribute":
            flood.append(row)
            continue
        spec = {
            "parent_full": row["parent"],
            "parent_bare": p,
            "prop_full": row["prop"],
            "prop_bare": q,
            "xsd_type": row["xsdType"],
            "multiplicity": row["multiplicity"],
            "uom": row["uom"],
            "definition": row["definition"],
            "codelist_raw": row["codelist_raw"],
            "presence_key": p + "." + q,
            "id": p + "." + q,
            "group": group_for(p),
            "target_attribute": target_attribute_for(p),
            "target_property": target_property_for(p, q),
            "json_type": json_type_from_xsd(row["xsdType"]),
            "required": row["multiplicity"] in ("1..1", "1..*"),
            "min_items": 1 if row["multiplicity"] == "1..*" else None,
        }
        normal.append(spec)
    return normal, flood


def make_flood_spec(row, risk_type):
    q = row["prop_bare"]
    return {
        "parent_full": "uro:" + risk_type,
        "parent_bare": risk_type,
        "prop_full": row["prop"],
        "prop_bare": q,
        "xsd_type": row["xsdType"],
        "multiplicity": row["multiplicity"],
        "uom": row["uom"],
        "definition": row["definition"],
        "codelist_raw": "",
        "presence_key": risk_type + "." + q,
        "id": risk_type + "." + q,
        "group": "disasterRiskAttribute",
        "target_attribute": "+uro-bldgDisasterRiskAttribute",
        "target_property": risk_type + "/" + q,
        "json_type": json_type_from_xsd(row["xsdType"]),
        "required": row["multiplicity"] in ("1..1", "1..*"),
        "min_items": 1 if row["multiplicity"] == "1..*" else None,
    }


def resolve_codelist(spec, available):
    prop_bare = spec["prop_bare"]
    norm = normalize_codelist(prop_bare, spec["codelist_raw"])
    if norm is None:
        return None
    if norm == "key-dependent":
        return "key-dependent"
    if (
        norm == "BuildingDetailAttribute_buildingStructureOrgType.xml"
        and norm not in available
        and "BuildingDetailAttribute_buildingStructureType.xml" in available
    ):
        return "BuildingDetailAttribute_buildingStructureType.xml"
    if norm in available:
        return norm
    return "MISSING:" + norm


class DatasetReader:
    def __init__(self, path):
        self.path = Path(path)
        self._cl = {}
        if self.path.is_dir():
            self.kind = "folder"
            self._init_folder()
        elif self.path.is_file() and zipfile.is_zipfile(self.path):
            self.kind = "zip"
            self._init_zip()
        else:
            raise ValueError("Dataset is neither a folder nor a zip file: " + str(path))

    def _init_folder(self):
        root = self.path
        self._bldg = []
        bldg_dir = root / "udx" / "bldg"
        if bldg_dir.is_dir():
            files = sorted(bldg_dir.glob("*.gml"))
            if not files:
                files = sorted(bldg_dir.rglob("*.gml"))
            for f in files:
                self._bldg.append((f.relative_to(root).as_posix(), f.stat().st_size))
        cdir = root / "codelists"
        if cdir.is_dir():
            for f in sorted(cdir.glob("*.xml")):
                self._cl[f.name] = f
        self._zip = None

    def _init_zip(self):
        self._zip = zipfile.ZipFile(self.path)
        self._bldg = []
        for n in self._zip.namelist():
            if n.endswith("/"):
                continue
            m = re.search(r"(^|/)udx/bldg/([^/]+\.gml)$", n)
            if m:
                self._bldg.append((n, self._zip.getinfo(n).file_size))
            m2 = re.search(r"(^|/)codelists/([^/]+\.xml)$", n)
            if m2:
                self._cl[m2.group(2)] = n
        self._bldg.sort(key=lambda x: x[0])

    def bldg_entries(self):
        return list(self._bldg)

    def codelist_names(self):
        return sorted(self._cl)

    def read_codelist(self, name):
        target = self._cl[name]
        if self.kind == "folder":
            return target.read_bytes()
        return self._zip.read(target)

    def open_bldg(self, name):
        if self.kind == "folder":
            return open(self.path / name, "rb")
        return self._zip.open(name, "r")

    def fingerprint(self):
        items = sorted(Path(name).name + ":" + str(size) for name, size in self._bldg)
        return hashlib.sha1("\n".join(items).encode()).hexdigest()


def split_tag(tag):
    if tag.startswith("{"):
        uri, _, local = tag[1:].partition("}")
        return uri, local
    return "", tag


def is_uro_uri(uri):
    return "/iur/uro/" in uri


def is_bldg_uri(uri):
    return "/citygml/building/" in uri


def is_group_uri(uri):
    return "/citygml/cityobjectgroup/" in uri


def is_city_object_member(uri, local):
    return local == "cityObjectMember" and "/citygml/" in uri


def is_ade_leaf(elem, local):
    return (
        len(elem) == 0
        and bool(local)
        and local[0].islower()
        and not local.endswith("Attribute")
    )


def is_parent_type(local):
    return bool(local) and local[0].isupper()


def find_parent_id(city_obj):
    for el in city_obj.iter():
        if not isinstance(el.tag, str):
            continue
        uri, local = split_tag(el.tag)
        if local == "parent" and is_group_uri(uri):
            href = el.get(XLINK_HREF)
            if href:
                return href.rsplit("#", 1)[-1]
            return None
    return None


def analyze_stream(stream):
    attr_count = defaultdict(int)
    bldg_sets = []
    bldg_ids = {}
    groups = []
    bldg_count = 0
    members = 0
    context = ET.iterparse(stream, events=("start", "end"))
    root = None
    for event, elem in context:
        if root is None:
            root = elem
            continue
        if event != "end":
            continue
        if not isinstance(elem.tag, str):
            continue
        uri, local = split_tag(elem.tag)
        if not is_city_object_member(uri, local):
            continue
        member_attrs = set()
        stack = [(elem, None)]
        while stack:
            current, parent = stack.pop()
            for child in current:
                if not isinstance(child.tag, str):
                    continue
                curi, clocal = split_tag(child.tag)
                child_parent = parent
                if is_uro_uri(curi) and is_parent_type(clocal):
                    child_parent = clocal
                if is_uro_uri(curi) and is_ade_leaf(child, clocal):
                    key = (clocal, child_parent or "unknown")
                    member_attrs.add(key)
                    attr_count[key] += 1
                stack.append((child, child_parent))
        city_obj = None
        for child in elem:
            if isinstance(child.tag, str):
                city_obj = child
                break
        if city_obj is not None:
            curi, clocal = split_tag(city_obj.tag)
            if clocal in ("Building", "BuildingPart") and is_bldg_uri(curi):
                if clocal == "Building":
                    bldg_count += 1
                idx = len(bldg_sets)
                bldg_sets.append(member_attrs)
                gid = city_obj.get(GML_ID)
                if gid:
                    bldg_ids[gid] = idx
            elif clocal == "CityObjectGroup" and is_group_uri(curi):
                groups.append((find_parent_id(city_obj), member_attrs))
        members += 1
        elem.clear()
        if members % 1000 == 0:
            root.clear()
    for parent_id, attrs in groups:
        if parent_id is None:
            continue
        idx = bldg_ids.get(parent_id)
        if idx is not None:
            bldg_sets[idx].update(attrs)
    return {
        "attr_count": dict(attr_count),
        "bldg_sets": bldg_sets,
        "bldg_count": bldg_count,
        "members": members,
    }


def scan_presence(reader):
    attr_count = defaultdict(int)
    member_with = defaultdict(int)
    bldg_count = 0
    members_total = 0
    errors = []
    entries = reader.bldg_entries()
    total = len(entries)
    for idx, (name, _size) in enumerate(entries, 1):
        try:
            with reader.open_bldg(name) as fh:
                result = analyze_stream(fh)
        except Exception as exc:
            errors.append({"file": Path(name).name, "error": str(exc)})
            continue
        bldg_count += result["bldg_count"]
        members_total += result["members"]
        for key, cnt in result["attr_count"].items():
            attr_count[key] += cnt
        for attrs in result["bldg_sets"]:
            for key in attrs:
                member_with[key] += 1
        if idx % 20 == 0 or idx == total:
            print(f"  scanned {idx}/{total} files", file=sys.stderr)
    attrs_out = {}
    all_keys = set(attr_count) | set(member_with)
    for leaf, parent in sorted(all_keys, key=lambda k: (k[1], k[0])):
        key = parent + "." + leaf
        attrs_out[key] = {
            "count": attr_count.get((leaf, parent), 0),
            "members": member_with.get((leaf, parent), 0),
        }
    present = sorted(k for k, v in attrs_out.items() if v["members"] > 0)
    return {
        "fingerprint": reader.fingerprint(),
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "source": {"kind": reader.kind, "path": str(reader.path)},
        "bldgFileCount": total,
        "bldgCount": bldg_count,
        "members": members_total,
        "attributeCounts": attrs_out,
        "presentKeys": present,
        "errors": errors,
    }


def parse_codelist_entries(data):
    root = ET.fromstring(data)
    out = []
    for d in root.iter(GML + "Definition"):
        nm = d.find(GML + "name")
        de = d.find(GML + "description")
        if nm is not None and nm.text:
            out.append((nm.text.strip(), (de.text.strip() if de is not None and de.text else "")))
    return out


def parse_translations_md(path):
    text = Path(path).read_text(encoding="utf-8")
    result = {}
    cur = None
    for line in text.splitlines():
        m = re.match(r"^### `([^`]+)`", line)
        if m:
            cur = m.group(1)
            result.setdefault(cur, {})
            continue
        if cur:
            m = re.match(r"^\|\s*`([^`]+)`\s*\|\s*([^|]*)\|\s*([^|]*)\|", line)
            if m:
                code = m.group(1).strip()
                if code.lower() == "code":
                    continue
                ja = m.group(2).strip()
                en = m.group(3).strip()
                if en:
                    result[cur][code] = {"ja": ja, "en": en}
    return result


def parse_old_mapping_rules(path):
    if not Path(path).exists():
        return {}
    data = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    cls = (data.get("mapping") or {}).get("codelists") or {}
    result = {}
    for fn, obj in cls.items():
        entries = {}
        for entry in obj.get("entries", []):
            en = entry.get("label_en")
            if en:
                entries[str(entry.get("code"))] = {"ja": entry.get("label_ja", ""), "en": en}
        if entries:
            result[fn] = entries
    return result


def load_standard_codelists(path):
    data = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
    return set(data.get("codelists") or [])


def load_translations_file(path):
    p = Path(path)
    if not p.exists():
        return {}
    data = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    return data.get("translations") or {}


def build_translations_data(md_path, old_path, standard=None, existing_path=None):
    md = parse_translations_md(md_path)
    old = parse_old_mapping_rules(old_path)
    merged = {}
    existing = {}
    if existing_path and Path(existing_path).exists():
        existing = load_translations_file(existing_path)
    for fn, codes in existing.items():
        if standard is not None and fn not in standard:
            continue
        for code, val in codes.items():
            if val.get("en"):
                merged.setdefault(fn, {})[str(code)] = {
                    "ja": val.get("ja", ""),
                    "en": val["en"],
                }
    for src in (md, old):
        for fn, codes in src.items():
            if standard is not None and fn not in standard:
                continue
            for code, val in codes.items():
                if not val.get("en"):
                    continue
                merged.setdefault(fn, {}).setdefault(
                    str(code), {"ja": val.get("ja", ""), "en": val["en"]}
                )

    def sort_key(c):
        try:
            return (0, int(c))
        except ValueError:
            return (1, c)

    out = {}
    for fn in sorted(merged):
        out[fn] = {c: merged[fn][c] for c in sorted(merged[fn], key=sort_key)}
    return {
        "metadata": {
            "description": "Curated codelist label translations",
            "keying": ["codelist", "code", "ja"],
        },
        "translations": out,
    }


def lookup_en(translations, codelist, code, ja):
    d = translations.get(codelist, {}).get(str(code))
    if d and d.get("en") and (d.get("ja") or "").strip() == (ja or "").strip():
        return d["en"]
    return None


def slot_annotations(row):
    ann = {}
    if row.get("xsdType"):
        ann["xsdType"] = row["xsdType"]
    if row.get("multiplicity"):
        ann["multiplicity"] = row["multiplicity"]
    if row.get("uom"):
        ann["uom"] = row["uom"]
    if row.get("codelist_raw"):
        ann["codelist"] = row["codelist_raw"]
    return ann


def row_slot(row, range_name="AttributeMapping"):
    d = {"range": range_name}
    desc = (row.get("definition") or "").strip()
    if desc:
        d["description"] = desc
    ann = slot_annotations(row)
    if ann:
        d["annotations"] = ann
    return d


def make_schema_dict(rows):
    sel = selected_rows(rows)
    by_parent = defaultdict(list)
    for row in sel:
        by_parent[row["parent_bare"]].append(row)

    classes = {}

    def slots_for(parent, exclude=()):
        out = {}
        for row in by_parent.get(parent, []):
            if row["prop_bare"] in exclude:
                continue
            out[row["prop_bare"]] = row_slot(row)
        return out

    classes["UroConfig"] = {
        "tree_root": True,
        "attributes": {
            "configVersion": {"range": "string", "required": True},
            "dataset": {"range": "Dataset", "required": True},
            "conventions": {"range": "Conventions"},
            "codelists": {"range": "Codelist", "multivalued": True, "inlined": True},
            "untranslated": {
                "range": "UntranslatedEntry",
                "multivalued": True,
                "inlined_as_list": True,
            },
            "warnings": {
                "range": "Warning",
                "multivalued": True,
                "inlined_as_list": True,
            },
            "attributes": {"range": "AttributesConfig", "required": True},
        },
    }
    classes["Dataset"] = {
        "attributes": {
            "id": {"range": "string", "required": True},
            "name": {"range": "string"},
            "source": {"range": "DatasetSource", "required": True},
            "citygmlVersion": {"range": "string"},
            "ade": {"range": "string"},
            "featureTypes": {"range": "string", "multivalued": True},
        }
    }
    classes["DatasetSource"] = {
        "attributes": {
            "kind": {"range": "SourceKindEnum", "required": True},
            "path": {"range": "string", "required": True},
        }
    }
    classes["Conventions"] = {
        "attributes": {
            "attributePrefix": {"range": "string"},
            "labelFields": {"range": "LabelFields"},
        }
    }
    classes["LabelFields"] = {
        "attributes": {"ja": {"range": "string"}, "en": {"range": "string"}}
    }
    classes["Codelist"] = {
        "attributes": {
            "name": {"identifier": True, "required": True, "range": "string"},
            "source": {"range": "string", "required": True},
            "keyDependent": {"range": "boolean"},
            "entries": {
                "range": "CodelistEntry",
                "multivalued": True,
                "inlined_as_list": True,
            },
        }
    }
    classes["CodelistEntry"] = {
        "attributes": {
            "code": {"range": "string", "required": True},
            "label": {"range": "Label", "required": True},
        }
    }
    classes["Label"] = {
        "attributes": {
            "ja": {"range": "string", "required": True},
            "en": {"range": "string"},
        }
    }
    classes["UntranslatedEntry"] = {
        "attributes": {
            "codelist": {"range": "string", "required": True},
            "code": {"range": "string", "required": True},
            "ja": {"range": "string"},
        }
    }
    classes["Warning"] = {
        "attributes": {
            "code": {"range": "WarningCodeEnum", "required": True},
            "attributeId": {"range": "string"},
            "message": {"range": "string"},
        }
    }
    classes["AttributeMapping"] = {
        "attributes": {
            "source": {"range": "SourceInfo", "required": True},
            "target": {"range": "TargetInfo", "required": True},
            "codelist": {"range": "string"},
        }
    }
    classes["SourceInfo"] = {
        "attributes": {
            "parent": {"range": "string", "required": True},
            "property": {"range": "string", "required": True},
            "xsdType": {"range": "string", "required": True},
            "multiplicity": {"range": "MultiplicityEnum", "required": True},
            "uom": {"range": "string"},
            "definition": {"range": "string"},
        }
    }
    classes["TargetInfo"] = {
        "attributes": {
            "attribute": {"range": "string", "required": True},
            "property": {"range": "string", "required": True},
            "jsonType": {"range": "JsonTypeEnum", "required": True},
            "required": {"range": "boolean", "required": True},
            "minItems": {"range": "integer"},
        }
    }

    building_id_slots = slots_for("BuildingIDAttribute")
    building_detail_slots = slots_for("BuildingDetailAttribute")
    large_customer_slots = slots_for("LargeCustomerFacilityAttribute")
    public_survey_slots = slots_for("PublicSurveyDataQualityAttribute")
    key_value_slots = slots_for("KeyValuePairAttribute")

    data_quality_slots = slots_for(
        "DataQualityAttribute", exclude=("publicSurveyDataQualityAttribute",)
    )
    data_quality_slots["publicSurveyDataQualityAttribute"] = {
        "range": "PublicSurveyDataQualityAttributeConfig"
    }

    risk_class_attrs = {}
    for rp in RISK_PARENTS:
        slots = slots_for(rp)
        if rp in FLOOD_PARENTS:
            if "rankOrg" not in slots:
                slots["rankOrg"] = {
                    "range": "AttributeMapping",
                    "annotations": {
                        "xsdType": "gml:CodeType",
                        "multiplicity": "0..1",
                    },
                }
            if "depth" not in slots:
                slots["depth"] = {
                    "range": "AttributeMapping",
                    "annotations": {
                        "xsdType": "gml:LengthType",
                        "multiplicity": "0..1",
                        "uom": "m",
                    },
                }
        risk_class_attrs[rp] = slots

    classes["BuildingIDAttributeConfig"] = {"attributes": building_id_slots}
    classes["BuildingDetailAttributeConfig"] = {"attributes": building_detail_slots}
    classes["LargeCustomerFacilityAttributeConfig"] = {
        "attributes": large_customer_slots
    }
    classes["DataQualityAttributeConfig"] = {"attributes": data_quality_slots}
    classes["PublicSurveyDataQualityAttributeConfig"] = {
        "attributes": public_survey_slots
    }
    classes["KeyValuePairAttributeConfig"] = {"attributes": key_value_slots}
    for rp in RISK_PARENTS:
        classes[rp + "Config"] = {"attributes": risk_class_attrs[rp]}

    disaster_slots = {rp: {"range": rp + "Config"} for rp in RISK_PARENTS}
    classes["DisasterRiskAttributeConfig"] = {"attributes": disaster_slots}

    classes["AttributesConfig"] = {
        "attributes": {
            "buildingIDAttribute": {"range": "BuildingIDAttributeConfig"},
            "buildingDetailAttribute": {"range": "BuildingDetailAttributeConfig"},
            "largeCustomerFacilityAttribute": {
                "range": "LargeCustomerFacilityAttributeConfig"
            },
            "dataQualityAttribute": {"range": "DataQualityAttributeConfig"},
            "disasterRiskAttribute": {"range": "DisasterRiskAttributeConfig"},
            "keyValuePairAttribute": {"range": "KeyValuePairAttributeConfig"},
        }
    }

    enums = {
        "MultiplicityEnum": {
            "permissible_values": {"0..1": None, "1..1": None, "0..*": None, "1..*": None}
        },
        "JsonTypeEnum": {
            "permissible_values": {
                k: None
                for k in [
                    "label",
                    "measure",
                    "percentage",
                    "string",
                    "integer",
                    "boolean",
                    "object",
                ]
            }
        },
        "SourceKindEnum": {"permissible_values": {"folder": None, "zip": None}},
        "WarningCodeEnum": {
            "permissible_values": {
                "attribute_not_present": None,
                "codelist_missing": None,
            }
        },
    }

    return {
        "id": "https://w3id.org/plateau/uro-config",
        "name": "uro_config",
        "title": "PLATEAU i-UR CityJSON extension configuration schema",
        "description": (
            "LinkML schema defining the standard structure of dataset-specific "
            "PLATEAU i-UR (uro) extension configuration YAML files, including all "
            "attributes selected in the attribute analysis Excel."
        ),
        "prefixes": {
            "linkml": "https://w3id.org/linkml/",
            "uro": "https://w3id.org/plateau/uro/",
        },
        "imports": ["linkml:types"],
        "default_range": "string",
        "classes": classes,
        "enums": enums,
    }


def write_schema(excel_path, out_path):
    rows = load_excel_rows(excel_path)
    schema = make_schema_dict(rows)
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        yaml.safe_dump(
            schema,
            f,
            sort_keys=False,
            allow_unicode=True,
            default_flow_style=False,
            width=4096,
            indent=2,
        )
    print("Wrote LinkML schema to", out_path)


def find_linkml_validate():
    env = os.environ.get("LINKML_VALIDATE")
    if env and Path(env).exists():
        return env
    found = shutil.which("linkml-validate")
    if found:
        return found
    candidates = [
        "/home/kellyrsch/mscthesis/linkml-tutorial/venv/bin/linkml-validate",
    ]
    for c in candidates:
        if Path(c).exists():
            return c
    return None


def validate_with_linkml(schema_path, config_path):
    exe = find_linkml_validate()
    if not exe:
        print(
            "Warning: linkml-validate not found; skipping LinkML validation",
            file=sys.stderr,
        )
        return False
    cmd = [exe, "-s", str(schema_path), "-C", "UroConfig", str(config_path)]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        print("LinkML validation failed:", file=sys.stderr)
        print(proc.stdout, file=sys.stderr)
        print(proc.stderr, file=sys.stderr)
        raise SystemExit(1)
    out = (proc.stdout or "").strip()
    print("LinkML validation:", out or "OK")
    return True


def sanitize_id(text):
    return re.sub(r"[^A-Za-z0-9._-]+", "_", text).strip("_") or "dataset"


def default_dataset_id(path):
    p = Path(path)
    name = p.stem if p.is_file() else p.name
    return sanitize_id(name)


def base_value_for_spec(spec, label_value):
    jt = spec["json_type"]
    if jt == "label":
        return label_value
    if jt == "measure":
        return {"value": 1.0, "uom": spec.get("uom") or "m"}
    if jt == "percentage":
        return {"value": 50.0, "uom": "%"}
    if jt == "string":
        return "example"
    if jt == "integer":
        return 1
    if jt == "boolean":
        return True
    return {}


def pick_label_for_spec(spec, config):
    cl = spec.get("codelist")
    if cl and cl != "key-dependent" and cl in config.get("codelists", {}):
        entries = config["codelists"][cl].get("entries", [])
        if entries:
            return dict(entries[0]["label"])
    if cl == "key-dependent":
        for fn in sorted(config.get("codelists", {})):
            if fn.startswith("KeyValuePairAttribute_key") and config["codelists"][fn].get("entries"):
                return dict(config["codelists"][fn]["entries"][0]["label"])
    return {"ja": "example", "en": "example"}


def make_example_cityjson(ext, config, included_specs, dataset_id):
    attrs = {}
    for spec in included_specs:
        label_value = pick_label_for_spec(spec, config)
        value = base_value_for_spec(spec, label_value)
        if spec["multiplicity"] in ("0..*", "1..*"):
            value = [value]
        attr = spec["target_attribute"]
        if attr == "+uro-bldgKeyValuePairAttribute":
            items = attrs.setdefault(attr, [{}])
            items[0][spec["target_property"]] = value
            continue
        obj = attrs.setdefault(attr, {})
        path = spec["target_property"].split("/")
        cur = obj
        for seg in path[:-1]:
            cur = cur.setdefault(seg, {})
        cur[path[-1]] = value
    return {
        "type": "CityJSON",
        "version": "2.0",
        "extensions": {
            "uro": {"url": ext["url"], "version": ext["version"]}
        },
        "transform": {
            "scale": [0.001, 0.001, 0.001],
            "translate": [0.0, 0.0, 0.0],
        },
        "metadata": {
            "title": "Example CityJSON feature for dataset-specific uro extension (" + dataset_id + ")"
        },
        "CityObjects": {
            "example-1": {"type": "Building", "attributes": attrs}
        },
        "vertices": [],
    }


def validate_example(ext, example):
    errors = []
    resolver = jsonschema.RefResolver.from_schema(ext)
    for cid, co in example["CityObjects"].items():
        allowed = ext["extraAttributes"].get(co["type"], {})
        for k, v in co.get("attributes", {}).items():
            if k not in allowed:
                errors.append(cid + ": unknown attribute " + k)
                continue
            validator = Draft7Validator(allowed[k], resolver=resolver)
            for err in validator.iter_errors(v):
                errors.append(cid + " " + k + ": " + err.message)
    return errors


def build_extensions(included_specs, dataset_id):
    definitions = {}
    definitions["label"] = {
        "type": "object",
        "properties": {
            "ja": {"type": "string"},
            "en": {"type": ["string", "null"]},
        },
        "required": ["ja", "en"],
        "additionalProperties": False,
    }
    definitions["measure"] = {
        "type": "object",
        "properties": {
            "value": {"type": "number"},
            "uom": {"type": "string"},
        },
        "required": ["value", "uom"],
        "additionalProperties": False,
    }
    definitions["percentage"] = {
        "type": "object",
        "properties": {
            "value": {"type": "number"},
            "uom": {"enum": ["%"]},
        },
        "required": ["value", "uom"],
        "additionalProperties": False,
    }

    props = defaultdict(dict)
    requireds = defaultdict(list)

    def def_for_parent(parent_bare):
        if parent_bare == "BuildingIDAttribute":
            return "buildingIDAttribute"
        if parent_bare == "BuildingDetailAttribute":
            return "buildingDetailAttribute"
        if parent_bare == "LargeCustomerFacilityAttribute":
            return "largeCustomerFacilityAttribute"
        if parent_bare == "DataQualityAttribute":
            return "bldgDataQualityAttribute"
        if parent_bare == "PublicSurveyDataQualityAttribute":
            return "publicSurveyDataQuality"
        if parent_bare == "KeyValuePairAttribute":
            return "keyValuePair"
        if parent_bare in RISK_PARENTS:
            return parent_bare
        raise ValueError("unknown parent " + parent_bare)

    def prop_key(spec):
        tp = spec["target_property"]
        if "/" in tp:
            return tp.split("/")[-1]
        return tp

    def base_schema(jt):
        if jt in ("label", "measure", "percentage"):
            return {"$ref": "#/definitions/" + jt}
        if jt == "string":
            return {"type": "string"}
        if jt == "integer":
            return {"type": "integer"}
        if jt == "boolean":
            return {"type": "boolean"}
        return {"type": "object"}

    risk_present = set()
    public_survey_present = False
    for spec in included_specs:
        p = spec["parent_bare"]
        if p in RISK_PARENTS:
            risk_present.add(p)
        if p == "PublicSurveyDataQualityAttribute":
            public_survey_present = True
        defname = def_for_parent(p)
        key = prop_key(spec)
        base = base_schema(spec["json_type"])
        if spec["multiplicity"] in ("0..*", "1..*"):
            schema = {"type": "array", "items": base}
            if spec["min_items"] is not None:
                schema["minItems"] = spec["min_items"]
        else:
            schema = base
        props[defname][key] = schema
        if spec["required"]:
            requireds[defname].append(key)

    for rp in RISK_PARENTS:
        if rp in risk_present:
            props["bldgDisasterRiskAttribute"][rp] = {
                "$ref": "#/definitions/" + rp
            }

    if public_survey_present:
        props["bldgDataQualityAttribute"]["publicSurveyDataQualityAttribute"] = {
            "$ref": "#/definitions/publicSurveyDataQuality"
        }

    for defname in list(props):
        obj = {
            "type": "object",
            "properties": props[defname],
            "additionalProperties": False,
        }
        req = requireds.get(defname) or []
        if req:
            obj["required"] = req
        definitions[defname] = obj

    if "keyValuePair" in props:
        definitions["bldgKeyValuePairAttribute"] = {
            "type": "array",
            "items": {"$ref": "#/definitions/keyValuePair"},
        }

    top_map = [
        ("+uro-buildingIDAttribute", "buildingIDAttribute"),
        ("+uro-buildingDetailAttribute", "buildingDetailAttribute"),
        ("+uro-largeCustomerFacilityAttribute", "largeCustomerFacilityAttribute"),
        ("+uro-bldgDisasterRiskAttribute", "bldgDisasterRiskAttribute"),
        ("+uro-bldgKeyValuePairAttribute", "bldgKeyValuePairAttribute"),
        ("+uro-bldgDataQualityAttribute", "bldgDataQualityAttribute"),
    ]
    extra = {}
    for attr, defname in top_map:
        if defname in definitions:
            extra[attr] = {"$ref": "#/definitions/" + defname}

    url = RAW_BASE_URL + "/datasets/" + dataset_id + "/uro_" + dataset_id + ".ext.json"
    ext = {
        "type": "CityJSONExtension",
        "name": "uro",
        "url": url,
        "version": EXTENSION_VERSION,
        "versionCityJSON": "2.0",
        "description": (
            "Dataset-specific extension for selected i-UR (uro) attributes; codelist "
            "values are represented as Japanese/English labels (see dataset YAML config)."
        ),
        "definitions": definitions,
        "extraRootProperties": {},
        "extraAttributes": {
            "Building": extra,
            "BuildingPart": dict(extra),
        },
        "extraSemanticSurfaces": {},
        "extraCityObjects": {},
    }
    return ext


def build_dataset(args):
    dataset_path = Path(args.dataset)
    reader = DatasetReader(dataset_path)
    dataset_id = args.id or default_dataset_id(dataset_path)
    out_dir = Path(args.out_dir)
    dataset_dir = out_dir / dataset_id
    dataset_dir.mkdir(parents=True, exist_ok=True)
    cache_dir = dataset_dir / ".cache"
    cache_dir.mkdir(parents=True, exist_ok=True)

    excel_path = Path(args.excel)
    if not excel_path.exists():
        raise SystemExit("Excel not found: " + str(excel_path))
    rows = load_excel_rows(excel_path)
    sel = selected_rows(rows)

    schema_path = Path(args.schema)
    if not schema_path.exists():
        write_schema(excel_path, schema_path)

    translations_path = Path(args.translations)
    if not translations_path.exists():
        raise SystemExit("Translations file not found: " + str(translations_path))
    translations = load_translations_file(translations_path)
    standard_path = Path(args.standard_codelists)
    if not standard_path.exists():
        raise SystemExit("Standard codelists file not found: " + str(standard_path))
    standard_codelists = load_standard_codelists(standard_path)
    dataset_translations_path = dataset_dir / (
        "uro_" + dataset_id + ".dataset_translations.yaml"
    )
    dataset_translations = load_translations_file(dataset_translations_path)

    cache_file = cache_dir / ("uro_" + dataset_id + ".attribute_presence.json")
    fp = reader.fingerprint()
    presence = None
    if cache_file.exists() and not args.rescan:
        try:
            cached = json.loads(cache_file.read_text(encoding="utf-8"))
            if cached.get("fingerprint") == fp:
                presence = cached
                print("Using cached attribute presence:", cache_file)
        except Exception:
            presence = None
    if presence is None:
        print("Scanning dataset attribute presence (full scan)...", file=sys.stderr)
        presence = scan_presence(reader)
        cache_file.write_text(
            json.dumps(presence, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        print("Wrote attribute presence cache:", cache_file)

    present_keys = set(presence.get("presentKeys", []))
    available = set(reader.codelist_names())

    normal_specs, flood_rows = make_specs(sel)
    warnings = []
    included = []
    for spec in normal_specs:
        if spec["presence_key"] not in present_keys:
            warnings.append(
                {
                    "code": "attribute_not_present",
                    "attributeId": spec["id"],
                    "message": "Selected attribute not present in dataset",
                }
            )
            continue
        included.append(spec)
    expanded_flood = False
    for row in flood_rows:
        for rt in FLOOD_PARENTS:
            key = rt + "." + row["prop_bare"]
            if key in present_keys:
                included.append(make_flood_spec(row, rt))
                expanded_flood = True
    if flood_rows and not expanded_flood:
        warnings.append(
            {
                "code": "attribute_not_present",
                "attributeId": "FloodingRiskAttribute.depth",
                "message": "Selected attribute not present in dataset",
            }
        )

    resolved = []
    referenced = set()
    for spec in included:
        cl = resolve_codelist(spec, available)
        if cl and cl.startswith("MISSING:"):
            missing = cl.split(":", 1)[1]
            warnings.append(
                {
                    "code": "codelist_missing",
                    "attributeId": spec["id"],
                    "message": "Codelist " + missing + " not found in dataset",
                }
            )
            continue
        if cl == "key-dependent":
            for n in sorted(n for n in available if KEY_DEP_RE.match(n)):
                referenced.add(n)
            spec["codelist"] = "key-dependent"
        elif cl:
            referenced.add(cl)
            spec["codelist"] = cl
        else:
            spec["codelist"] = None
        resolved.append(spec)
    included = resolved

    catalog = {}
    untranslated = []
    missing_general = defaultdict(list)
    missing_dataset = defaultdict(list)
    for fn in sorted(referenced):
        data = reader.read_codelist(fn)
        entries = []
        for code, ja in parse_codelist_entries(data):
            if fn in standard_codelists:
                en = lookup_en(translations, fn, code, ja)
                if en is None:
                    missing_general[fn].append((code, ja))
            else:
                en = lookup_en(dataset_translations, fn, code, ja)
                if en is None:
                    missing_dataset[fn].append((code, ja))
            entries.append({"code": code, "label": {"ja": ja, "en": en}})
            if en is None:
                untranslated.append({"codelist": fn, "code": code, "ja": ja})
        catalog[fn] = {
            "source": "codelists/" + fn,
            "keyDependent": bool(KEY_DEP_TRUE_RE.match(fn)),
            "entries": entries,
        }

    attributes = {}
    for spec in included:
        src = {
            "parent": spec["parent_full"],
            "property": spec["prop_full"],
            "xsdType": spec["xsd_type"],
            "multiplicity": spec["multiplicity"],
        }
        if spec["uom"]:
            src["uom"] = spec["uom"]
        if spec["definition"]:
            src["definition"] = spec["definition"]
        tgt = {
            "attribute": spec["target_attribute"],
            "property": spec["target_property"],
            "jsonType": spec["json_type"],
            "required": spec["required"],
        }
        if spec["min_items"] is not None:
            tgt["minItems"] = spec["min_items"]
        mapping = {"source": src, "target": tgt}
        if spec.get("codelist"):
            mapping["codelist"] = spec["codelist"]
        p = spec["parent_bare"]
        if p in RISK_PARENTS:
            dr = attributes.setdefault("disasterRiskAttribute", {})
            rt = dr.setdefault(p, {})
            rt[spec["prop_bare"]] = mapping
        elif p == "PublicSurveyDataQualityAttribute":
            dq = attributes.setdefault("dataQualityAttribute", {})
            ps = dq.setdefault("publicSurveyDataQualityAttribute", {})
            ps[spec["prop_bare"]] = mapping
        else:
            attributes.setdefault(spec["group"], {})[spec["prop_bare"]] = mapping

    attributes = {k: attributes[k] for k in GROUP_ORDER if k in attributes}

    config = {
        "configVersion": CONFIG_VERSION,
        "dataset": {
            "id": dataset_id,
            "name": args.name or dataset_id,
            "source": {"kind": reader.kind, "path": str(dataset_path)},
            "citygmlVersion": "2.0",
            "ade": "i-UR 3.2",
            "featureTypes": ["Building", "BuildingPart"],
        },
        "conventions": {
            "attributePrefix": "+uro-",
            "labelFields": {"ja": "ja", "en": "en"},
        },
        "codelists": catalog,
    }
    if untranslated:
        config["untranslated"] = untranslated
    if warnings:
        config["warnings"] = warnings
    config["attributes"] = attributes

    config_path = dataset_dir / ("uro_" + dataset_id + ".config.yaml")
    with open(config_path, "w", encoding="utf-8") as f:
        yaml.safe_dump(
            config,
            f,
            sort_keys=False,
            allow_unicode=True,
            default_flow_style=False,
            width=4096,
            indent=2,
        )
    print("Wrote config:", config_path)

    if not args.no_validate:
        validate_with_linkml(schema_path, config_path)

    ext = build_extensions(included, dataset_id)
    ext_path = dataset_dir / ("uro_" + dataset_id + ".ext.json")
    with open(ext_path, "w", encoding="utf-8") as f:
        json.dump(ext, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("Wrote extension:", ext_path)

    example = make_example_cityjson(ext, config, included, dataset_id)
    example_path = dataset_dir / ("uro_" + dataset_id + ".example.json")
    with open(example_path, "w", encoding="utf-8") as f:
        json.dump(example, f, ensure_ascii=False, indent=2)
        f.write("\n")
    errs = validate_example(ext, example)
    if errs:
        print("Example validation FAILED:")
        for e in errs:
            print("  " + e)
        raise SystemExit(1)
    print("Wrote and validated example:", example_path)

    print("Included attributes:", len(included))
    print("Warnings:", len(warnings))
    print("Codelists:", len(catalog))
    print("Untranslated labels:", len(untranslated))
    if missing_general:
        print("Missing translations -> general dictionary:")
        for fn in sorted(missing_general):
            print("  " + fn + ": " + str(len(missing_general[fn])))
    if missing_dataset:
        print(
            "Missing translations -> dataset dictionary ("
            + str(dataset_translations_path)
            + "):"
        )
        for fn in sorted(missing_dataset):
            print("  " + fn + ": " + str(len(missing_dataset[fn])))


def main():
    parser = argparse.ArgumentParser(description="Build dataset-specific PLATEAU uro CityJSON extensions")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_schema = sub.add_parser("schema", help="Generate the LinkML config schema from the Excel selection")
    p_schema.add_argument("--excel", default=str(DEFAULT_EXCEL))
    p_schema.add_argument("-o", "--output", default=str(DEFAULT_SCHEMA))

    p_tr = sub.add_parser("translations", help="Build the curated ja->en translation dictionary")
    p_tr.add_argument("--md", default=str(TRANSLATIONS_MD))
    p_tr.add_argument("--old-rules", default=str(OLD_MAPPING_RULES))
    p_tr.add_argument("--standard-codelists", default=str(STANDARD_CODELISTS))
    p_tr.add_argument("-o", "--output", default=str(DEFAULT_TRANSLATIONS))

    p_build = sub.add_parser("build", help="Build config + extension for a dataset folder or zip")
    p_build.add_argument("dataset")
    p_build.add_argument("--id", default=None)
    p_build.add_argument("--name", default=None)
    p_build.add_argument("--excel", default=str(DEFAULT_EXCEL))
    p_build.add_argument("--translations", default=str(DEFAULT_TRANSLATIONS))
    p_build.add_argument("--standard-codelists", default=str(STANDARD_CODELISTS))
    p_build.add_argument("--schema", default=str(DEFAULT_SCHEMA))
    p_build.add_argument("--out-dir", default=str(DEFAULT_DATASETS_DIR))
    p_build.add_argument("--rescan", action="store_true")
    p_build.add_argument("--no-validate", action="store_true")

    args = parser.parse_args()
    if args.cmd == "schema":
        write_schema(args.excel, args.output)
    elif args.cmd == "translations":
        standard_path = Path(args.standard_codelists)
        if not standard_path.exists():
            raise SystemExit("Standard codelists file not found: " + str(standard_path))
        standard = load_standard_codelists(standard_path)
        data = build_translations_data(
            args.md, args.old_rules, standard=standard, existing_path=args.output
        )
        out = Path(args.output)
        out.parent.mkdir(parents=True, exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            yaml.safe_dump(
                data,
                f,
                sort_keys=False,
                allow_unicode=True,
                default_flow_style=False,
                width=4096,
                indent=2,
            )
        print("Wrote translations to", out)
    elif args.cmd == "build":
        build_dataset(args)


if __name__ == "__main__":
    main()
