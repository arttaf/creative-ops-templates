# Naming Convention

Consistent names make assets findable, sortable and checkable by script.

## Pattern

```
project_asset-type_description_vNN[_status].ext
```

Example: `springlaunch_banner_hero-wide_v03.png`
Example: `springlaunch_banner_hero-wide_v04_final.png`

## Rules
| Part | Rule |
|---|---|
| project | lowercase letters and digits only, no separators |
| asset-type | one of the allowed types below |
| description | lowercase letters, digits and hyphens |
| version | `v` plus two digits: `v01`, `v02`, `v10` |
| status | optional: `draft`, `review`, `approved`, `final` |
| extension | lowercase |

Parts are separated by a single underscore. No spaces, capitals or other punctuation.

## Allowed asset types
`banner`, `logo`, `icon`, `social`, `deck`, `doc`, `video`, `audio`, `photo`, `illustration`, `layout`, `other`

## Checking
```
python3 scripts/asset_naming_check.py path/to/folder
```
