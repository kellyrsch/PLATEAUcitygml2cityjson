# PLATEAU GitHub Use Cases — Building UOM ADE (`uro:`) Attribute Analysis (v3)

Prompt (OpenCode DeepSeek V4.1 Flash 1017): 
> For a new PLATEAU use case GitHub repository analysis, I want you to search for all building Urban Object Module ADE attributes (according to the documentation on https://www.mlit.go.jp/plateaudocument/toc4/toc4_02/toc4_02_03/toc4_02_03_02/) in the following 15 GitHub repositories: 
> 1.	Urban-structure-analysis: https://github.com/Project-PLATEAU/Urban-structure-analysis 
> 2.	landscape-design-tool: https://github.com/Project-PLATEAU/landscape-design-tool 
> 3.	Fire-Spread-Simulator: https://github.com/Project-PLATEAU/Fire-Spread-Simulator 
> 4.	Fluid-dynamics-simulator: https://github.com/Project-PLATEAU/Fluid-dynamics-simulator 
> 5.	PLATEAU-VIEW-5.0: https://github.com/Project-PLATEAU/PLATEAU-VIEW-5.0 
> 6.	Earthquake-simulation-tools: https://github.com/Project-PLATEAU/Earthquake-simulation-tools 
> 7.	snow-removal-prioritization-system: https://github.com/Project-PLATEAU/snow-removal-prioritization-system 
> 8.	snow-removal-prioritization-system-data: https://github.com/Project-PLATEAU/snow-removal-prioritization-system-data 
> 9.	SAR-Hazard-Estimator: https://github.com/Project-PLATEAU/SAR-Hazard-Estimator 
> 10.	SolarPotential: https://github.com/Project-PLATEAU/SolarPotential 
> 11.	Disaster-Prevention-Planner: https://github.com/Project-PLATEAU/Disaster-Prevention-Planner 
> 12.	Building-collapse-detector: https://github.com/Project-PLATEAU/Building-collapse-detector 
> 13.	RealEstateID-matching-system: https://github.com/Project-PLATEAU/RealEstateID-matching-system 
> 14.	Disaster-damage-simulator: https://github.com/Project-PLATEAU/Disaster-damage-simulator
> 15.	QGIS-DisasterWastePlugin: https://github.com/Project-PLATEAU/QGIS-DisasterWastePlugin 
> 
> Write the results to a markdown file called “plateau_github_use_case_analysis_v3.md” and store it in the folder /home/kellyrsch/mscthesis/. Make the output file relatively simple with the following things included: 
> -	Overview table with analysed repositories (name with link, use case as stated in README with English translation, short description of the use case, commit analysed)
> -	Also include indirect/pre-processed usage 
> -	Cross-repository summary, with the repositories, a complete list of which (uro) attributes are used/referenced/dead/etc. including their “parent” attribute (e.g. ‘uro:SurveyYear’ can be both ‘uro:BuildingDetailAttribute’ and ‘uro:LargeCustomerFacilityAttribute’) in > the form “attribute [parent attribute]”, the most important attributes for this use case, and the overall verdict 
> -	Cross-repository attribute matrix, indicating the attributes (again with parent attribute) and how and in which repositories they are used 
> -	Chapter with short per-repository analyses
> -	Any other chapters that you deem necessary (e.g. for reproducibility) 
> 
> Do not make the report too long or extensive though, it should still be easy to read through. 


**Prepared:** 2026-11-24  
**Scope:** 15 Project PLATEAU repositories. This report searches for **building Urban Object Module (UOM) ADE attributes** only, as defined in MLIT's 3D City Model Standard Product Specification, §4.2.3.2 “bldg:Buildingの拡張属性” ([source](https://www.mlit.go.jp/plateaudocument/toc4/toc4_02/toc4_02_03/toc4_02_03_02/)).  
**Method:** static search for `uro:` attributes, XPath/JSON keys, `uro_`/prefix-stripped fields, and preprocessed column names; each hit traced to read/write/join/validation/flatten/display usage; cross-checked against the documented building UOM types. Direct, indirect/preprocessed, and dead/unused usage are distinguished.

## 0. Documented building UOM scope (13 types)

| UOM type | Documented building properties |
|---|---|
| `uro:BuildingIDAttribute` | `buildingID`, `branchID`, `partID`, `prefecture`, `city` |
| `uro:BuildingDetailAttribute` | `serialNumberOfBuildingCertification`, `siteArea`, `totalFloorArea`, `buildingFootprintArea`, `buildingRoofEdgeArea`, `developmentArea`, `buildingStructureType`, `buildingStructureOrgType`, `fireproofStructureType`, `implementingBody`, `urbanPlanType`, `areaClassificationType`, `districtsAndZonesType`, `landUseType`, `reference`, `majorUsage`, `majorUsage2`, `orgUsage`, `orgUsage2`, `detailedUsage`, `detailedUsage2`, `detailedUsage3`, `groundFloorUsage`, `secondFloorUsage`, `thirdFloorUsage`, `basementUsage`, `basementFirstUsage`, `basementSecondUsage`, `vacancy`, `buildingCoverageRate`, `floorAreaRate`, `specifiedBuildingCoverageRate`, `specifiedFloorAreaRate`, `standardFloorAreaRate`, `buildingHeight`, `eaveHeight`, `note`, `surveyYear` |
| `uro:LargeCustomerFacilityAttribute` | `areaClassificationType`, `availability`, `capacity`, `class`, `districtsAndZonesType`, `inauguralDate`, `keyTenants`, `landUseType`, `name`, `note`, `owner`, `reference`, `surveyYear`, `totalFloorArea`, `totalStoreFloorArea`, `urbanPlanType`, `yearClosed`, `yearOpened` |
| `uro:RiverFloodingRiskAttribute` | `adminType`, `depth`, `description`, `duration`, `rank`, `rankOrg`, `scale` |
| `uro:TsunamiRiskAttribute` | `depth`, `description`, `rank`, `rankOrg` |
| `uro:HighTideRiskAttribute` | `depth`, `description`, `rank`, `rankOrg` |
| `uro:InlandFloodingRiskAttribute` | `depth`, `description`, `rank`, `rankOrg` |
| `uro:ReservoirFloodingRiskAttribute` | `depth`, `description`, `rank`, `rankOrg` |
| `uro:LandSlideRiskAttribute` | `areaType`, `description` |
| `uro:KeyValuePairAttribute` | `key`, `codeValue` |
| `uro:DataQualityAttribute` | `appearanceSrcDescLod0–4`, `geometrySrcDescLod0–4`, `lod1HeightType`, `lodType`, `thematicSrcDesc` |
| `uro:PublicSurveyDataQualityAttribute` | `geometrySrcDescLod0–4`, `publicSurveySrcDescLod0–4`, `srcScaleLod0–4` |
| `uro:RealEstateIDAttribute` | `realEstateIDOfBuilding`, `realEstateIDOfLand`, `realEstateIDOfBuildingUnitOwnership`, `numberOfRealEstateIDOfLand`, `numberOfBuildingUnitOwnership`, `matchingScore` |

**Not in scope:** non-building `uro` types (e.g. `LandUseDetailAttribute`, `RoadStructureAttribute`, port/indoor/IFC/construction types). Standard `bldg:` attributes are mentioned only as context and are not counted as UOM.

**Status symbols:** ● consumed / flattened / validated; ○ fallback or secondary; ◐ referenced, joined, parsed, or exposed but not consumed (incl. dead code); ✎ written output; `·` not present/used.

---

## 1. Overview of analysed repositories

| # | Repository | Use case (README, Japanese) | English | Short description | Commit |
|---|---|---|---|---|---|
| 1 | [Urban-structure-analysis](https://github.com/Project-PLATEAU/Urban-structure-analysis) | 都市構造評価ツール | Urban Structure Evaluation Tool | QGIS plugin computing urban-structure indicators from PLATEAU and open data | `8a146db` |
| 2 | [landscape-design-tool](https://github.com/Project-PLATEAU/landscape-design-tool) | 景観まちづくりDX v3.0 | Landscape Machizukuri DX v3.0 | Unity/PLATEAU tool for landscape simulation and outdoor-advertising regulation | `0111b2c` |
| 3 | [Fire-Spread-Simulator](https://github.com/Project-PLATEAU/Fire-Spread-Simulator) | 火災延焼シミュレーションシステム | City Fire Spread Simulation System | Converts CityGML into input files for a per-building fire-spread engine | `ca2e7b6` |
| 4 | [Fluid-dynamics-simulator](https://github.com/Project-PLATEAU/Fluid-dynamics-simulator) | 熱流体シミュレーションシステム | Heat-Fluid Simulation System | Web app for OpenFOAM-based urban heat/fluid simulation | `b6586b9` |
| 5 | [PLATEAU-VIEW-5.0](https://github.com/Project-PLATEAU/PLATEAU-VIEW-5.0) | PLATEAUデータプラットフォーム | PLATEAU Data Platform | Viewer, CityGML→3D Tiles/MVT converter, QC processors, and API | `c3fe100` |
| 6 | [Earthquake-simulation-tools](https://github.com/Project-PLATEAU/Earthquake-simulation-tools) | 建物振動シミュレーションシステム | Building Vibration Simulation System | Web app for earthquake building-response simulation and dashboards | `91a11aa` |
| 7 | [snow-removal-prioritization-system](https://github.com/Project-PLATEAU/snow-removal-prioritization-system) | 除雪優先度算出システム | Snow Removal Prioritisation System | Front-end for per-building snow load and removal priority | `b0a0208` |
| 8 | [snow-removal-prioritization-system-data](https://github.com/Project-PLATEAU/snow-removal-prioritization-system-data) | 除雪優先度算出システム（データ演算） | Snow Removal Prioritisation — Data Processing | Weather, snow, and building data generation | `040d18b` |
| 9 | [SAR-Hazard-Estimator](https://github.com/Project-PLATEAU/SAR-Hazard-Estimator) | SAR衛星を用いた建物被害判定 | SAR-based Building Damage Estimation | Integrates large- and small-SAR building-damage CSVs | `6e87f64` |
| 10 | [SolarPotential](https://github.com/Project-PLATEAU/SolarPotential) | 太陽光発電ポテンシャル推計 | Solar Power Potential Estimation | Solar radiation/reflection simulation and suitability judgment | `a175dd3` |
| 11 | [Disaster-Prevention-Planner](https://github.com/Project-PLATEAU/Disaster-Prevention-Planner) | 地区防災計画作成支援 | District Disaster Prevention Plan Support | Laravel app for district disaster-prevention plans | `a514568` |
| 12 | [Building-collapse-detector](https://github.com/Project-PLATEAU/Building-collapse-detector) | 家屋倒壊判定モジュール | Building Collapse Detection Module | Fortran/iRIC debris-flow building-collapse judge | `9fc799b` |
| 13 | [RealEstateID-matching-system](https://github.com/Project-PLATEAU/RealEstateID-matching-system) | 不動産ID付与 | Real Estate ID Matching | Matches buildings to registry data and writes real-estate IDs into CityGML | `ae08e47` |
| 14 | [Disaster-damage-simulator](https://github.com/Project-PLATEAU/Disaster-damage-simulator) | 水害・土砂災害の家屋被害額予測 | Flood/Sediment Disaster Damage Valuation | ArcGIS Pro toolkit for per-building damage cost | `2f712fd` |
| 15 | [QGIS-DisasterWastePlugin](https://github.com/Project-PLATEAU/QGIS-DisasterWastePlugin) | 災害廃棄物発生量シミュレーション | Disaster Waste Generation Simulation | QGIS plugin for waste volume and temporary-storage allocation | `92c4089` |

---

## 2. Cross-repository summary

| Repository | Building UOM attributes found (`attribute [parent]`) | Most important | Verdict |
|---|---|---|---|
| **Urban-structure-analysis** | `totalFloorArea` ● [`BuildingDetailAttribute`]; all other 37 BuildingDetail fields ◐ (joined/exposed); `depth` ◐, `scale` ◐ [`RiverFloodingRiskAttribute`] (dead) | `totalFloorArea` | Light UOM use; only `totalFloorArea` is consumed. Flood-risk table is dead data. |
| **Fire-Spread-Simulator** | `fireproofStructureType` ●, `buildingStructureType` ●, `districtsAndZonesType` ●, `totalFloorArea` ○, `buildingFootprintArea` ○ [`BuildingDetailAttribute`]; `key`/`codeValue` ◐ [`KeyValuePairAttribute`] (parsed, unused); `buildingID` only in tests | `fireproofStructureType`, `buildingStructureType` | Core UOM dependency with explicit fallback chains. |
| **PLATEAU-VIEW-5.0** | 20 BuildingDetail fields ● (flattened) + 11 usage fields ● (QC) + `surveyYear` ●; 5 BuildingID ●; 12 LargeCustomer ●; risk attributes ● (River/Tsunami/HighTide/Inland/Reservoir; LandSlide in Plateau 3); DataQuality ● (geometrySrcDescLodN, lodType, lod1HeightType, thematicSrcDesc); PublicSurveyDataQuality ● (srcScaleLodN, publicSurveySrcDescLodN, geometrySrcDescLodN); `realEstateIDOfBuilding` ●, `matchingScore` ● [`RealEstateIDAttribute`]; KeyValuePair ◐ (inspector label only) | BuildingDetail + BuildingID + DataQuality + risk | Platform-level, schema-complete; not a single use case. |
| **landscape-design-tool** | — | — | No building UOM. Uses `bldg:measuredHeight` and geometry only. |
| **Fluid-dynamics-simulator** | — | — | No building UOM. Geometry (OBJ/STL) only. |
| **Earthquake-simulation-tools** | — directly; indirect preprocessed `_NAME*`/`bui_floor` (structure/storeys) with external provenance | — | No in-repo UOM parsing; indirect only. |
| **snow-removal-prioritization-system** | — | — | Front-end only; no UOM. |
| **snow-removal-prioritization-system-data** | — | — | Uses standard `bldg:yearOfConstruction` + geometry; no UOM. |
| **SAR-Hazard-Estimator** | — | — | SAR CSV integration; no UOM. |
| **SolarPotential** | `buildingStructureType` ● [`BuildingDetailAttribute`]; `buildingID` ● [`BuildingIDAttribute`]; `key`/`codeValue` ● [`KeyValuePairAttribute`]; `depth` ◐ [`RiverFloodingRiskAttribute`], `depth` ◐ [`TsunamiRiskAttribute`], `description`/`areaType` ◐ [`LandSlideRiskAttribute`] (all dead) | `buildingStructureType`, `buildingID`, `KeyValuePair` | Structure/ID core; disaster-risk parsers are dead code. |
| **Disaster-Prevention-Planner** | — | — | No UOM; building IDs/coordinates only. |
| **Building-collapse-detector** | — directly; indirect preprocessed structure/year/storeys (external CSV/Shapefile) | — | No in-repo UOM parsing; indirect only. |
| **RealEstateID-matching-system** | `buildingStructureType` ●, `buildingFootprintArea` ● [`BuildingDetailAttribute`] (input); writes `realEstateIDOfBuilding`, `realEstateIDOfLand`, `realEstateIDOfBuildingUnitOwnership`, `numberOfRealEstateIDOfLand`, `numberOfBuildingUnitOwnership`, `matchingScore` ✎ [`RealEstateIDAttribute`] | structure, footprint, RealEstateID output | Only repository writing UOM output. |
| **Disaster-damage-simulator** | `buildingStructureType` ●, `totalFloorArea` ● [`BuildingDetailAttribute`]; `prefecture` ◐ [`BuildingIDAttribute`] (indirect/preprocessed) | `buildingStructureType`, `totalFloorArea` | Indirect but analytically important for damage valuation. |
| **QGIS-DisasterWastePlugin** | `buildingStructureType` ◐ [`BuildingDetailAttribute`] (indirect via `Bld_Str` 601/610, external worksheet) | `buildingStructureType` (indirect) | No in-repo UOM parsing; preprocessed building-point data. |

---

## 3. Cross-repository attribute matrix

### 3.1 `uro:BuildingDetailAttribute`

| Attribute | USA | Fire | VIEW | Solar | REID | DDS | QGIS |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| `serialNumberOfBuildingCertification` | ◐ | · | ● | · | · | · | · |
| `siteArea` | ◐ | · | ● | · | · | · | · |
| `totalFloorArea` | ● | ○ | ● | · | · | ● | · |
| `buildingFootprintArea` | ◐ | ○ | ● | · | ● | · | · |
| `buildingRoofEdgeArea` | ◐ | · | ● | · | · | · | · |
| `developmentArea` | ◐ | · | · | · | · | · | · |
| `buildingStructureType` | ◐ | ● | ● | ● | ● | ● | ◐ |
| `buildingStructureOrgType` | ◐ | · | · | · | · | · | · |
| `fireproofStructureType` | ◐ | ● | ● | · | · | · | · |
| `implementingBody` | ◐ | · | · | · | · | · | · |
| `urbanPlanType` | ◐ | · | ● | · | · | · | · |
| `areaClassificationType` | ◐ | · | ● | · | · | · | · |
| `districtsAndZonesType` | ◐ | ● | ● | · | · | · | · |
| `landUseType` | ◐ | · | ● | · | · | · | · |
| `reference` | ◐ | · | · | · | · | · | · |
| `majorUsage` | ◐ | · | ● (QC) | · | · | · | · |
| `majorUsage2` | ◐ | · | ● (QC) | · | · | · | · |
| `orgUsage` | ◐ | · | · | · | · | · | · |
| `orgUsage2` | ◐ | · | · | · | · | · | · |
| `detailedUsage` | ◐ | · | ● (QC) | · | · | · | · |
| `detailedUsage2` | ◐ | · | ● (QC) | · | · | · | · |
| `detailedUsage3` | ◐ | · | ● (QC) | · | · | · | · |
| `groundFloorUsage` | ◐ | · | ● (QC) | · | · | · | · |
| `secondFloorUsage` | ◐ | · | ● (QC) | · | · | · | · |
| `thirdFloorUsage` | ◐ | · | ● (QC) | · | · | · | · |
| `basementUsage` | ◐ | · | ● (QC) | · | · | · | · |
| `basementFirstUsage` | ◐ | · | ● (QC) | · | · | · | · |
| `basementSecondUsage` | ◐ | · | ● (QC) | · | · | · | · |
| `vacancy` | ◐ | · | ● | · | · | · | · |
| `buildingCoverageRate` | ◐ | · | ● | · | · | · | · |
| `floorAreaRate` | ◐ | · | ● | · | · | · | · |
| `specifiedBuildingCoverageRate` | ◐ | · | ● | · | · | · | · |
| `specifiedFloorAreaRate` | ◐ | · | ● | · | · | · | · |
| `standardFloorAreaRate` | ◐ | · | ● | · | · | · | · |
| `buildingHeight` | ◐ | · | ● | · | · | · | · |
| `eaveHeight` | ◐ | · | ● | · | · | · | · |
| `note` | ◐ | · | · | · | · | · | · |
| `surveyYear` | ◐ | · | ● (QC) | · | · | · | · |

Notes: USA joins the whole table, so all 38 fields are exposed but only `totalFloorArea` is consumed. Fire uses 5 fields; QGIS uses an indirect `Bld_Str` structure code, not the ADE field directly. VIEW flattens 20 fields and validates 11 usage fields + `surveyYear`.

### 3.2 Other building UOM types

| Type / attributes | USA | Fire | VIEW | Solar | REID | DDS | QGIS | Others |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| `BuildingIDAttribute`: `buildingID`, `branchID`, `partID`, `prefecture`, `city` | · | · (test-only) | ● all 5 | ● `buildingID` | · | ◐ `prefecture` | · | · |
| `LargeCustomerFacilityAttribute`: 18 fields | · | · | ● 12 flattened | · | · | · | · | · |
| `RiverFloodingRiskAttribute`: `adminType`, `depth`, `description`, `duration`, `rank`, `rankOrg`, `scale` | ◐ `depth`, `scale` (dead) | · | ● (rank/rankOrg/scale/adminType/description; depth/duration in Plateau 3) | ◐ `depth` (dead) | · | · | · | · |
| `TsunamiRiskAttribute`: `depth`, `description`, `rank`, `rankOrg` | · | · | ● (depth in Plateau 3) | ◐ `depth` (dead) | · | · | · | · |
| `HighTideRiskAttribute`: `depth`, `description`, `rank`, `rankOrg` | · | · | ● | · | · | · | · | · |
| `InlandFloodingRiskAttribute`: `depth`, `description`, `rank`, `rankOrg` | · | · | ● | · | · | · | · | · |
| `ReservoirFloodingRiskAttribute`: `depth`, `description`, `rank`, `rankOrg` | · | · | ● | · | · | · | · | · |
| `LandSlideRiskAttribute`: `areaType`, `description` | · | · | ● (Plateau 3) | ◐ (dead) | · | · | · | · |
| `KeyValuePairAttribute`: `key`, `codeValue` | · | ◐ parsed, unused | ◐ inspector label only | ● | · | · | · | · |
| `DataQualityAttribute`: appearance/geometry Lod, `lod1HeightType`, `lodType`, `thematicSrcDesc` | · | · | ● geometrySrcDescLodN, lodType, lod1HeightType, thematicSrcDesc | · | · | · | · | · |
| `PublicSurveyDataQualityAttribute`: geometry/publicSurvey/srcScale Lod | · | · | ● srcScaleLodN, publicSurveySrcDescLodN, geometrySrcDescLodN | · | · | · | · | · |
| `RealEstateIDAttribute`: 6 fields | · | · | ● `realEstateIDOfBuilding`, `matchingScore` | · | ✎ all 6 | · | · | · |

“Others” = landscape-design, Fluid-dynamics, Earthquake-simulation, snow-removal (front-end), snow-removal-data, SAR-Hazard-Estimator, Disaster-Prevention-Planner, Building-collapse-detector. Of these, Earthquake and Building-collapse consume **indirect preprocessed** structure/storeys/year values whose i-UR provenance is outside the repository; they are not direct UOM usage.

---

## 4. Per-repository analyses

### 4.1 Urban-structure-analysis
- Requires the `uro:BuildingDetailAttribute` layer and joins it to `bldg:Building` (`algorithms/utils/data_loader.py:76-86, 181-198`).
- Consumes only `totalFloorArea [BuildingDetailAttribute]` for living-area/population apportionment (`building_data_assigner.py:156-174, 519-540`); all other 37 BuildingDetail fields are joined/exposed but unused.
- Joins `uro:RiverFloodingRiskAttribute` optionally (`data_loader.py:101-123`), using `depth` and `scale` to create `flood_depth_l1/l2` (`:215-323`), but no metric or symbology consumes them → **dead**.
- Context: `bldg:usage`, `bldg:storeysAboveGround/BelowGround`, `bldg:yearOfConstruction` drive most logic; these are not UOM.

### 4.2 Fire-Spread-Simulator
- `uro:BuildingDetailAttribute` drives the fireproof/structure classification (`Resources/ElementAddSetting.xml:10-14, 26, 45`; `Controller/IntermediateCsvFileCreator.cs:124-285`).
- Used: `fireproofStructureType` ● (primary), `buildingStructureType` ● (secondary/primary), `districtsAndZonesType` ● (ZONE input), `totalFloorArea` ○ and `buildingFootprintArea` ○ (fallback thresholds).
- Bundled `plateaupy` parses the generic `uro:BuildingDetails` container (not one of the 13 documented types) and `uro:KeyValuePairAttribute` (`key`, `codeValue`); the fire-simulation conversion does not consume them (`Src/ExternalTools/Src_GeneFile/plateaupy/plbldg.py:174-183`). Only `KeyValuePairAttribute` is counted.
- `uro:buildingIDAttribute` appears only in tests; production uses `bldg:Building gml:id`.

### 4.3 PLATEAU-VIEW-5.0
- Attribute flattener defines 20 BuildingDetail, 5 BuildingID, 12 LargeCustomer, 5 risk-class, 4 DataQuality, and 2 RealEstateID attributes (`flow/engine/runtime/action-plateau-processor/src/plateau4/attribute_flattener/flatten_attributes.json`).
- Building usage QC reads 11 usage fields + `surveyYear` inside BuildingDetail (`plateau4/building_usage_attribute_validator.rs:20-30, 150-270`); city codes come from BuildingID.
- Missing-attribute detector checks DataQuality/PublicSurvey `geometrySrcDescLodN`, `srcScaleLodN`, `publicSurveySrcDescLodN` (`plateau4/missing_attribute_detector.rs:846-867, 1009-1052`).
- Plateau 3 flattener also handles disaster-risk attributes incl. `depth`, `duration`, and `LandSlideRiskAttribute` (`plateau3/attribute_flattener.rs:30-81, 109-241`).
- `KeyValuePair` appears only as an inspector display label (`extension/src/shared/plateau/featureInspector/parseAttributes.ts`), not in the flatten/QC pipeline.
- The Go API is schema-driven (`server/citygml/attributes.go`, `schema_defs.json`); this is schema coverage, not analytical use.

### 4.4 landscape-design-tool
- No building UOM. Reads `bldg:measuredHeight` only (`Runtime/VisualizeHeight/VisualizeHeight.cs:81`); otherwise geometry.

### 4.5 Fluid-dynamics-simulator
- No building UOM. CityGML upload was removed (`src/srcWeb/app/Http/Controllers/CityModelController.php:125-126`); models are FME-converted OBJ/STL geometry.

### 4.6 Earthquake-simulation-tools
- No direct UOM. Consumes preprocessed MVT properties (`bui_floor`, `_NAME*` structure names) for damage thresholds (`apps/viewer/src/lib/utils/DeckLayerFactory.ts:86-91, 203-217`; `packages/shared/src/constants/buildingDamageThresholds.ts:150-190`). Provenance is external; flagged indirect, not counted.

### 4.7 snow-removal-prioritization-system (front-end)
- No building UOM. Displays precomputed snow-load/priority records and building geometry.

### 4.8 snow-removal-prioritization-system-data
- No building UOM. Reads standard `bldg:yearOfConstruction` (`setup/getcitygmlinfo.py:658-688`), stores it as `construction_year`/`bld_year` (`setup/prepare_template.py:99`; `calc2025/bld/create_bld_data.py:68-70, 100-102`), and derives roof pitch from geometry.

### 4.9 SAR-Hazard-Estimator
- No building UOM. Integrates large/small SAR damage CSVs by building `fid` (`src/integrate_sar_analysis.py`).

### 4.10 SolarPotential
- Active: `buildingStructureType [BuildingDetailAttribute]` for wood/non-wood classification (`SRC/DLL/AggregateData/AggregateData.h:86-89`; `AggregateData.cpp:694-760, 899-903`); `buildingID [BuildingIDAttribute]` (`AggregateData.h:105-106`); `key`/`codeValue [KeyValuePairAttribute]` for local structure/floor codes (`AggregateData.h:90-92`; `AggregateData.cpp:907-1000`).
- Dead: XPath/parsers for `depth [RiverFloodingRiskAttribute]`, `depth [TsunamiRiskAttribute]`, `description`/`areaType [LandSlideRiskAttribute]` are defined (`AggregateData.h:79-83`; `AggregateData.cpp:369-692`) but never called; actual risk judgment uses external hazard polygons.

### 4.11 Disaster-Prevention-Planner
- No building UOM. Laravel app uses `bldg_id`, latitude/longitude, and Re:Earth embeds; only “Curotec”/`nunomaduro` false positives.

### 4.12 Building-collapse-detector
- No direct UOM. The Fortran solver receives structure/year/storey values (`func_cforce.f90:1-80`) from preprocessed CSV/Shapefile; i-UR provenance is external. Flagged indirect.

### 4.13 RealEstateID-matching-system
- Input: `buildingStructureType` and `buildingFootprintArea [BuildingDetailAttribute]` via `*_uro` columns/GFS (`matching/batch/src/main.py:95-96, 142-143, 159-160, 459-467`; `lod0RoofEdge.gfs:40-41, 55-56`).
- Output: writes `uro:bldgRealEstateIDAttribute/uro:RealEstateIDAttribute` with all six documented children (`main.py:997-1017, 1099-1161`): `realEstateIDOfBuilding`, `numberOfBuildingUnitOwnership`, `realEstateIDOfBuildingUnitOwnership`, `numberOfRealEstateIDOfLand`, `realEstateIDOfLand`, `matchingScore`.
- GFS `ElementPath` uses flat column names; exact nested ADE binding is implicit.

### 4.14 Disaster-damage-simulator
- Indirect/preprocessed: `buildingStructureType [BuildingDetailAttribute]` selects unit price and damage rate (`plateau/tools/python/cal_value_all.py:34, 80`; `cal_value_damage.py:132, 149`); `totalFloorArea [BuildingDetailAttribute]` multiplies unit price (`cal_value_all.py:81, 111`).
- `prefecture [BuildingIDAttribute]` is exported and used in layer symbology (`cal_value_all.py:80`; `plateau/symbol/*.lyrx`) but not in the damage calculation.

### 4.15 QGIS-DisasterWastePlugin
- No direct UOM. Requires a preprocessed building-point layer with `Bld_Str` (`src/dockwidget_main.py:168-174`); aggregation uses `Bld_Str` 601/610 for wood/non-wood (`src/processes/aggregate.py:90-101`).
- `Bld_Str` codes match the `uro:buildingStructureType` codelist, so this is an **indirect/preprocessed** link. Building year, total floor area, and floors are used in the external Excel worksheet, not in the plugin code.

---

## 5. Reproducibility

### 5.1 Snapshots

| Repository | Commit |
|---|---|
| Urban-structure-analysis | `8a146db` |
| landscape-design-tool | `0111b2c` |
| Fire-Spread-Simulator | `ca2e7b6` |
| Fluid-dynamics-simulator | `b6586b9` |
| PLATEAU-VIEW-5.0 | `c3fe100` |
| Earthquake-simulation-tools | `91a11aa` |
| snow-removal-prioritization-system | `b0a0208` |
| snow-removal-prioritization-system-data | `040d18b` |
| SAR-Hazard-Estimator | `6e87f64` |
| SolarPotential | `a175dd3` |
| Disaster-Prevention-Planner | `a514568` |
| Building-collapse-detector | `9fc799b` |
| RealEstateID-matching-system | `ae08e47` |
| Disaster-damage-simulator | `2f712fd` |
| QGIS-DisasterWastePlugin | `92c4089` |

### 5.2 Search patterns

```bash
# Direct ADE references
grep -rIn --exclude-dir=.git --exclude-dir=node_modules \
  -E "uro:(BuildingDetailAttribute|BuildingIDAttribute|LargeCustomerFacilityAttribute|RiverFloodingRiskAttribute|TsunamiRiskAttribute|HighTideRiskAttribute|InlandFloodingRiskAttribute|ReservoirFloodingRiskAttribute|LandSlideRiskAttribute|KeyValuePairAttribute|DataQualityAttribute|PublicSurveyDataQualityAttribute|RealEstateIDAttribute)" <repo>

# Attribute-level and prefix-stripped variants
grep -rIoh -E "uro:(totalFloorArea|buildingFootprintArea|buildingStructureType|fireproofStructureType|districtsAndZonesType|buildingHeight|eaveHeight|surveyYear|majorUsage|detailedUsage|groundFloorUsage|rank|rankOrg|depth|scale|adminType|description|duration|areaType|key|codeValue|buildingID|prefecture|matchingScore)" <repo>
grep -rIn -E "uro_[A-Za-z]+Attribute_|buildingStructureType_uro|buildingFootprintArea_uro" <repo>
```

### 5.3 Caveats

- Static analysis only; no runtime execution.
- Test fixtures, generated bundles, embedded schemas, and lock files were excluded from usage counts.
- “Dead” means defined/joined/parsed but no call site or downstream consumer was found in the snapshot; external hosts could invoke exported functions.
- Indirect/preprocessed usage (Earthquake, Building-collapse, QGIS-DisasterWastePlugin, Disaster-damage) is flagged as such because the i-UR-to-field mapping is outside the repository.
- The RealEstateID GFS mapping uses flat column names; the nested ADE XPath binding is implicit.
