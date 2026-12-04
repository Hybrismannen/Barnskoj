# Primary-source research leads (not image provenance)

The file `sourcing/provenance_research_leads.csv` records separately sourced starting points for specific image requirements. An official website with pictures is **not** an individually identified original photograph, drawing, file, licence, or commercial reproduction permission.

## Verified publishers and archives
- Jim Henson Company official programme page: https://www.henson.com/fraggle-rock/ — verifies characters and the existence of image material, not exact file provenance.
- Jim Henson Company archive (11 November 1981): https://www.henson.com/jimsredbook/2013/11/11111981/ — explicitly names Michael Frith's early design sketch of the Fraggle Five; no per-file reproduction grant.
- Official Moomin Shop: https://shop.moomin.com/pages/shop-by-character — confirms Tove Jansson authored original stories and characters; no specific illustration identity or licence.
- Smithsonian Elmo Puppet: https://americanhistory.si.edu/collections/object/nmah_1444757 — exact museum object already referenced by main image register; still requires photographer and per-image rights.
- SVT reference to Televinken: https://www.svt.se/kultur/rosten-bakom-televinken-ar-dod — a background pointer, not a rights-cleared original image.

## Requirements for promotion
Manually inspect a **particular** historic image/illustration and document its exact original object or issue, creator/photographer, object ID/archival reference, evidence of visual identity, licence and relevant character/person rights. Then update the canonical row in `images/requirements.csv` or `images/staged_requirements.csv` with independently supportable data. Run `scripts/validate_source_model.py`, `scripts/build_rights.py`, `scripts/build_wiki.py` and `scripts/doctor.py`. Never transform a lead into `SOURCE_CONFIRMED` merely because its publisher is official.

`python scripts/validate_provenance_leads.py` checks referential integrity; it **does not** test external links or legal permissions.
