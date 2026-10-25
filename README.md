# BOOX Go 7 Customizations

Personal dictionary styling and setup notes from a BOOX Go 7. These files were extracted from a customized device; compatibility with other BOOX models and firmware versions has not been verified.

## Compact Spanish Wikcionario definitions

[`css/wikcionario-compact.css`](css/wikcionario-compact.css) contains only the custom CSS additions, rather than a copy of BOOX's bundled stylesheet. It provides:

- 13px text and 1.3 line height within `.mw-parser-output` dictionary entries.
- Compact paragraph and heading spacing.
- Definition terms floated beside indented definitions.

The selectors target Wikcionario HTML containing `.mw-parser-output`. Other dictionaries may use different markup. The fixed text size uses `!important` and can override text sizing controls for matching content; edit the CSS to choose a different size.

### Installation

1. Connect the device by USB and open its internal shared storage.
2. Back up each existing `CSSNorm.css` to your computer before changing it.
3. Append the contents of `css/wikcionario-compact.css` to the end of each of these existing files, once:

   ```text
   Android/data/com.onyx.kreader/files/engine-resources/CSSNorm.css
   Android/data/com.onyx.dict/files/engine-resources/CSSNorm.css
   ```

4. Close and reopen NeoReader and Dictionary, then check a Spanish Wikcionario entry. Restart the device if necessary.

Do not replace the entire original stylesheet with this snippet. Both files on the source device contained identical stylesheet contents when this repository was prepared. Android or firmware restrictions may prevent access to these paths on other devices. App or firmware updates may replace these resources.

To undo the change, restore your saved originals. If you have made further edits since installation, remove just the appended rules instead.

## Spanish dictionary setup

The source device has these StarDict dictionaries under `dicts/` in internal shared storage:

| Folder | Dictionary | Source recorded in its metadata |
| --- | --- | --- |
| `Wikcionario-es-es/` | Wikcionario Español-Español | https://xxyzz.github.io/wiktionary_stardict/ |
| `reader-dict-es-es/` | reader.dict ES | https://www.reader-dict.com |

Obtain dictionaries from their providers and follow their installation and licensing instructions. Keep the related StarDict files together in a dictionary folder under `dicts/`, then select or scan for the dictionary in the device's dictionary settings. Exact menus may vary by firmware.

The installed Wikcionario metadata identifies snapshot `2026-09-01`, author `xxyzz`, and declares CC BY-SA 4.0. The reader.dict metadata identifies a 2026 release and a copyright notice. Dictionary data and generated search indexes are not included in this repository; their redistribution terms have not been reviewed.

The installed dictionary-specific `es-es.css` and BOOX `.onyxdict/onyxdict.css` matched their available backup copies. They are not included because those comparisons did not establish custom changes.

## Fonts

The source device has these files in its internal-storage `fonts/` folder:

- `Bookerly-Regular.ttf`
- `Bookerly-Italic.ttf`
- `Bookerly-Bold.ttf`
- `Bookerly-BoldItalic.ttf`

Font binaries are not included, and this repository does not grant permission to redistribute them. If you have appropriately licensed copies, place them in `fonts/` and select the font in the reader's font menu. Font selection and other app preferences are not exported here.

## Scope and verification

The CSS snippet was checked against both installed app stylesheets and the reader's saved pre-customization backup. This confirms the extracted additions; it is not a visual test or a compatibility test on another device. No personal reading history, annotations, books, account settings, complete Android folders, or backup files are included.

Firmware and app versions were not captured. When reporting compatibility, include your model, firmware, app version, and a dictionary entry that demonstrates the behavior, without personal information.
