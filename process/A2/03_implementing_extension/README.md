# Implementing the uro CityJSON Extension (dataset-specific)

This folder contains the implementation (by OpenCode with model DeepSeek V4.1 Flash 1017) for automatically generating a **dataset-specific CityJSON Extension + YAML configuration** from a PLATEAU CityGML dataset (unzipped folder or `.zip`), plus the LinkML schema, translation dictionaries and a Hachioji test run.

## Methodology

Input: a PLATEAU dataset folder/zip (needs `codelists/*.xml` and `udx/bldg/*.gml`) + the attribute selection Excel (`../01_analysing_attributes/PLATEAU_ADE_Attribute_Analysis.xlsx`, sheet `Mapping`, include = `Yes`).

Pipeline (`build_uro.py build <dataset> --id <dataset-id>`):

1. **Dataset adapter** reads either an unzipped folder or a `.zip` (no extraction needed).
2. **Attribute presence scan** streams all `udx/bldg/*.gml` files (ported from `plateau_ade_analysis_v3.py`), collects `(parent complexType, leaf)` uro attributes for Buildings/BuildingParts, and caches the result in `datasets/<id>/.cache/uro_<id>.attribute_presence.json` (keyed by a file-list fingerprint).
3. **Attribute selection** = Excel `Yes` rows intersected with attributes actually present in the dataset.
4. **Codelists** are read from the dataset's own `codelists/*.xml` (`gml:name` = code, `gml:description` = Japanese label). Selected attributes whose codelist file is missing are skipped with a warning.
5. **Labels instead of codes**: codelist values become `{"ja": "...", "en": "..."}` (generic `label` definition in the extension; the config's codelist catalog keeps the code as the mapping key).
6. **Config YAML** is written to `datasets/<id>/uro_<id>.config.yaml` and validated against the LinkML schema.
7. **CityJSON Extension** is written to `datasets/<id>/uro_<id>.ext.json` (only included attributes; generic `label` type; required/minItems from ADE cardinality; risk types split per type; Building + BuildingPart).
8. A **sample CityJSON** (`uro_<id>.example.json`) is generated and validated against the extension.

Primary outputs per dataset:

- `datasets/<id>/uro_<id>.config.yaml`
- `datasets/<id>/uro_<id>.ext.json`
- `datasets/<id>/uro_<id>.example.json`
- `datasets/<id>/uro_<id>.dataset_translations.yaml`
- `datasets/<id>/.cache/uro_<id>.attribute_presence.json`

## Files in this folder

- `build_uro.py` — generator (subcommands: `schema`, `translations`, `build`).
- `schema/uro_config.schema.yaml` — LinkML schema defining the standard config structure with an explicit class/slot model of every selected attribute (validated against the LinkML metamodel and used with `linkml-validate -s ... -C UroConfig`).
- `translations/standard_codelists.yaml` — whitelist of nationwide/standard codelists (seeded from `Scope` in `../02_mapping_ADE/PLATEAU_codelist_translations.md`).
- `translations/uro_label_translations.yaml` — general translation dictionary, **only** for whitelisted nationwide/standard codelists.
- `datasets/<id>/uro_<id>.dataset_translations.yaml` — dataset-specific translation dictionary (same format), only for city/dataset-specific codelists used by that dataset.

## Translation rule

- Lookup key is `(codelist, code, ja)`.
- **Nationwide/standard codelists** (in `standard_codelists.yaml`): use the general dictionary; if a translation is missing, translate it in-session and add it to the general dictionary.
- **City/dataset-specific codelists** (anything not in the whitelist): use the dataset-specific dictionary; if missing, translate it in-session and add it to that dataset's dictionary — **never** to the general dictionary.
- The generator itself does not write translations: it reports missing labels (and records them under `untranslated` with `en: null`); translations are added to the right dictionary and the build is rerun.
- English place-name labels in the Hachioji run were derived from the open `code4fukui/address-japan` dataset (GSI-based romanization) and formatted consistently, e.g. `Sapporo, Hokkaido`, `Chuo Ward, Sapporo`; remaining labels are translated manually/in-session.

## Usage

```bash
python3 build_uro.py schema
python3 build_uro.py translations
python3 build_uro.py build /path/to/dataset --id <dataset-id>
```

`build` uses the LinkML CLI (`linkml-validate`) found via `$LINKML_VALIDATE`, `$PATH`, or the local tutorial venv path.

The original baseline files and v0.3.0 extension live in `../02_mapping_ADE/` and are referenced for the translations markdown and old mapping rules only.
