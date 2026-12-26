# BOOX Go 7 Customizations

Personal dictionary styling and setup notes from a BOOX Go 7. These files were extracted from a customized device; compatibility with other BOOX models and firmware versions has not been verified.

## Compact Spanish Wikcionario definitions

[`css/wikcionario-compact.css`](css/wikcionario-compact.css) contains only the custom CSS additions, rather than a copy of BOOX's bundled stylesheet. It provides:

- 15px text and 1.3 line height within `.mw-parser-output` dictionary entries.
- Compact paragraph and heading spacing.
- Definition terms floated beside indented definitions. The number deliberately has no `clear: left`: BOOX's engine misplaces a cleared float when a new `<dl>` follows one ending in a list, dropping "2" below its definition (seen on `cubrirse` and `desaparecer`).

NeoReader's dictionary panel justifies and hyphenates definitions ("fe-/menino") and CSS cannot stop it: on 2026-12-14 (firmware 4.3.1), `hyphens: none` (plus the `-webkit-`, `-epub-` and `adobe-hyphenate` forms) and `text-align: left`, all `!important`, had no effect in either `CSSNorm.css` or in the dictionary's own `es-es.css`, through full reboots, and neither did changing an entry's `lang="es"` to `lang="zxx"` or putting the same properties in an inline `style` on the entry's `<section>` (inline colours do render). All were reverted. The panel hyphenates even when the book's own hyphenation is off, and the Dictionary app has no setting for it, so this needs a NeoReader fix.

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

## reader.dict definition font size

[`css/dictionary-font-size.css`](css/dictionary-font-size.css) sets BOOX dictionary
content (`.keyword_explain` and its descendants) to 13px text and 1.3
line height. Wikcionario has a separate 15px override. reader.dict uses plain HTML without Wikcionario's
`.mw-parser-output` wrapper, so the Wikcionario-only rule does not match it.
This rule applies to other dictionaries using BOOX's content wrapper as well.

Back up and append this snippet once to all three existing files:

```text
Android/data/com.onyx.kreader/files/engine-resources/CSSNorm.css
Android/data/com.onyx.dict/files/engine-resources/CSSNorm.css
dicts/.onyxdict/onyxdict.css
```

Keep the existing Wikcionario rules. Close and reopen NeoReader and Dictionary
(or restart the device), then check a reader.dict entry in both apps. Restore
the backups or remove the appended snippet to undo it. The content selector
avoids changing ordinary book text in the shared engine stylesheet.

The snippet was installed on the connected device and all three files were
read back to verify their contents. The user reported that it did not affect reader.dict sizing; use the app’s
font settings for that dictionary.

## Spanish dictionary setup

The source device has these StarDict dictionaries under `dicts/` in internal shared storage:

| Folder | Dictionary | Source recorded in its metadata |
| --- | --- | --- |
| `Wikcionario-es-es/` | Wikcionario Español-Español | https://xxyzz.github.io/wiktionary_stardict/ |
| `reader-dict-es-es/` | reader.dict ES | https://www.reader-dict.com |
| `koreader-dicts-es-es/` | Español - KOReader Dicts | https://danielgregorini.github.io/koreader-dicts/en/es-es/ |

Obtain dictionaries from their providers and follow their installation and licensing instructions. Keep the related StarDict files together in a dictionary folder under `dicts/`, then select or scan for the dictionary in the device's dictionary settings. Exact menus may vary by firmware.

The installed Wikcionario is release `20261215` (snapshot `2026-12-01`), author `xxyzz`, CC BY-SA 4.0, installed 2026-12-15 with the local patches re-applied (except `revolcar` and `revolcarse`, which this release defines). It is the first with `5dd3cee`, so `vividas` and `ennegrecidas` now find their verbs. Releases come from tags the maintainer pushes (he removed the schedule on 2026-12-15) and use a monthly Wikcionario snapshot dated the 1st. The files are linked from the project page, not attached to the GitHub release. So a Wikcionario edit reaches a release about 4–7 weeks later: download `es-es.tar.zst` from https://xxyzz.github.io/wiktionary_stardict/, replace the files in `dicts/Wikcionario-es-es/`, and delete the `*.dict.bgl.*.index` caches there so BOOX rebuilds them.

Some entries (about 1% of the 2026-09-01 snapshot) have senses without definition text because the Wikcionario page is a stub. Fix the page on Wikcionario, and to see it before the next release, patch the local copy with [`tools/stardict_patch.py`](tools/stardict_patch.py) (`show DIR WORD`, then `set DIR WORD new.html`; a headword with several entries is `WORD#N`; `add DIR WORD new.html` inserts a new headword and `alias DIR FORM WORD` makes another form look it up). A newer release overwrites hand patches; `encaramar` was patched this way on 2026-12-01, and `revolcar` and `revolcarse` on 2026-12-05 (their pages got definitions on 2026-11-11 to 13, after the 2026-11-01 snapshot). `frescor` had no Wikcionario page; it was created on 2026-12-05 and will appear in the first release built after that. On 2026-12-07 (wording reconciled with a Codex draft) the stub pages `recapitular` and `sofrenar` got definitions on Wikcionario and were patched locally; `rayano` and `proveniente` had no page, were created that day, and will appear in the next release (the patch tool can only replace existing headwords). On 2026-12-08 the stub pages `apiadar`, `apiadarse` and `restar` (all seven senses, checked against the current DLE) got Codex-reconciled definitions on Wikcionario and were patched locally; `restar` has separate transitive and intransitive entries, patched as `restar#1` and `restar#2`. The same day `frescor`, `rayano` and `proveniente` got `{{DLE}}` references on every sense, and `recapitular`'s uncited sense 2 was merged into sense 1 (the DLE's single sense covers it), now cited to the DLE and re-patched locally. On 2026-12-09 the stub `turnar` got Codex-reconciled definitions (common sense first; the Mexican legal sense cited to the DLE) and was patched as `turnar#1`/`turnar#2`; `pócima` and `comodón` had no page, were created that day, and were added to the local copy with `add` (plus aliases `pócimas`, `comodona`, `comodones`, `comodonas`). BOOX looks up only exact headwords and the forms listed in each dictionary's `.syn`; it does no stemming. The Wikcionario build derives `.syn` from the page's inflection templates (`{{es.adj}}`, `{{es.sust}}`, `{{es.v}}`). That is why `venideras` failed: `venidero` has no `{{es.adj}}`. The local copy now aliases `venidera`, `venideros` and `venideras` to it (and `{{es.adj}}` was added to the Wikcionario page the same day, so later releases list those forms), and `juntillas` to `a pie juntillas`. To fix `juntillas` for every Wiktionary-based dictionary, a `juntillas` page was created on Wikcionario the same day in the style used for words found only in a phrase (`{{impropia|Se usa solo en la locución …}}`, as on `tutiplén`, `cimarra` and `vilo`, which all three installed dictionaries include), cited to the DLE's `pie` article. On 2026-12-10 the stubs `encapotar`, `encapotarse` (sky sense first) and the transitive `atentar` got Codex-reconciled definitions on Wikcionario, `atentado` got the DLE's first sense ("agresión o desacato grave a la autoridad, u ofensa contra un principio u orden"), and `hierbajo` and `chillido` were created; all were patched or added locally (aliases `hierbajos`, `chillidos`). Two misses that day were not Wikcionario gaps: the build links only a participle's masculine singular to its verb (`tendido` → `tender`, but `tendidas` → the adjective `tendido` only), and it lists no verb forms with attached pronouns (`disimulándolas`). KOReader Dicts resolves both from the same Wikcionario data, so the fix belongs in the xxyzz build, and no local aliases were added. The participle half was proposed in [xxyzz/wiktionary_stardict#20](https://github.com/xxyzz/wiktionary_stardict/pull/20); the maintainer closed it on 2026-12-11 and fixed it another way in [`5dd3cee`](https://github.com/xxyzz/wiktionary_stardict/commit/5dd3ceef5) ("[es] extract form of POS sections"): the build now reads Wikcionario's "Forma …" pages and links each form to the pages its definition links to (`disimuladas` → `disimulado` and `disimular`), so it reaches releases after 2026-12-15. That only links the verb when the form page names it: `tendidas` and `tendida` used `{{f.adj2|tendido|…|part=x}}`, which links only `tendido`, so on 2026-12-11 both were switched to `{{forma participio|tendido|…|v=tender|adjetivo=s}}` (about 18 Wikcionario pages use the `part=x` form). Forms with attached pronouns are not yet proposed. On 2026-12-11 the stub `envidiar` got Codex-reconciled definitions on Wikcionario, and `pasarela` (the DLE's five senses) and `restante` (adjective, plus the mathematical noun; `{{es.adj|ng}}` so builds list `restantes`) were created; all were patched or added locally (aliases `pasarelas`, `restantes`). On 2026-12-12 `apelar` got the DLE's first sense ("recurrir a alguien o valerse de algo"), missing although the page existed; the stub `ofrecerse` got its four general pronominal senses (the Venezuelan sense moved to 5); `tambaleante` was created; and `embestida`, until then only a participle form page, got the noun senses. All four are Codex-reconciled, cited to the DLE, and patched or added locally (aliases `tambaleantes`, `embestidas`). On 2026-12-13 the 2001 stubs `repasar` (reached from `repaso`; nine DLE senses, study and re-explaining first) and `repasarse` (the vessel sense, rezumarse) and, ahead of the reader (a scan of the rest of *El refugio* for forms whose every entry is empty), `contemplar` were filled, Codex-reconciled, cited to the DLE, and patched locally. `rezagados` (the DLE has no `rezagado` entry, only `rezagar(se)`), `panda` (its group sense was already there) and `acurrucada` (its form page names `acurrucarse`, so releases with `5dd3cee` resolve it) needed no change. On 2026-12-14 the 2001 stubs `despreciarse` (the DLE's disused pronominal sense), `descuidar` (five senses; its old sense 1 described the pronominal use) and `descuidarse`, reached from screenshots, and, ahead of the reader, `chillar` (six senses), `retorcer` and `retorcerse` were filled; `malhumor`, the DLE's one-word variant of `mal humor`, was created (`{{pron-graf|g1=mal humor}}`, as on `enseguida`). All are Codex-reconciled, cited to the DLE, and patched or added locally (alias `malhumores`). `proveniente`, created on 2026-12-07 when the patch tool could not add headwords, was added locally that day (alias `provenientes`). `contertulio` and `barullo` were complete; they, and `malhumor` as well, failed because of the EPUB's word joiner before the dash (see below). `desenfundadas` needed no change (its form page names `desenfundar`). On 2026-12-15 the stub `tapizar`, the empty disused sense of `derrochar` (its sense 2 was also widened beyond "servicios básicos") and a missing "encoger el cuerpo" sense of `acurrucarse` were done from screenshots, and, ahead of the reader, `desintegrar`, `desintegrarse` and `retroceder`; all Codex-reconciled, cited to the DLE (except the older squatting sense of `acurrucarse`, which the DLE lacks), and patched locally. `vividas` and `ennegrecidas` needed no page change (their form pages name the verb, so releases with `5dd3cee` should resolve them). On 2026-12-16 the stubs `desorbitar`, `recapacitar`, `atarse` (plus the missing "tie oneself" sense) and `mordiscar` were done from screenshots, and, ahead of the reader, `remorder`, `remorderse`, `desilusionar` and `desilusionarse`; all Codex-reconciled, cited to the DLE, and patched locally. `devórame` and `tendiéndole` found nothing because the build has no forms with attached pronouns other than `-se`; proposed upstream as [xxyzz/wiktionary_stardict#21](https://github.com/xxyzz/wiktionary_stardict/pull/21) (infinitive and gerund only, so not `devórame`). On 2026-12-17 the maintainer asked for the forms to be added to Wikcionario's `{{es.v}}` table instead; that was not pursued, so these lookups remain a known limitation (select the verb without the pronoun, or add a local `alias`). On 2026-12-17, from screenshots, `estribación` and `respondón` were created (only their inflected form pages existed), the stubs `convenirse` and `rachar` were filled, `racha` sense 1 was widened to bad luck as well as good, `espolón` got the mountain sense (and "calificación" corrected to "calcificación"), and `agobiar`, where every word of each definition was a link, was rewritten with few links and its current sense first; ahead of the reader, `desconsolar`, `desconsolarse`, `sonreír` and `sonreírse` were done. All are Codex-reconciled, cited to the DLE (older uncited senses of `espolón` and `racha` were left as they were), and patched or added locally (aliases `estribaciones`, `respondona`, `respondones`, `respondonas`). `Mercader` needed no change (the capital letter matched the surname entry; `mercader` is defined), nor did `tendida` (its page has named `tender` since 2026-12-11). On 2026-12-18, from screenshots, `polifacético` was created (the plural's form page, "Forma del plural de polifacético", had nothing to link to) and `cantarín` was created; the stubs `riscar` (reached from the noun `risco`) and `merendarse` (reached from the noun `merienda`) were filled; ahead of the reader, `horrorizar`, `horrorizarse` and `palmear` were done. `palmear` gained the "pat" sense its book uses (`palmeó la espalda`), which the DLE lacks; it is cited to the RAE's *Diccionario del estudiante*. All are Codex-reconciled and patched or added locally (aliases `cantarina`, `cantarines`, `cantarinas`, `polifacética`, `polifacéticos`, `polifacéticas`; `palmear#1` is now the intransitive entry, as on the page). `adrede` was complete: its one empty panel did not recur on a second lookup and the book text was clean. `remorhaz`, a game monster, is not a dictionary word. On 2026-12-19, ahead of reading *La piedra de cristal*, `recostar`, `recostarse` (three senses, including the DRAE 2001 "lie down for a while" and a thing leaning on another) and `ocuparse` (four senses) were filled, Codex-reconciled and patched locally. On 2026-12-20, from screenshots, `latiente`, `indeleblemente` and `marronáceo` were created (no page existed, and the scan of empty entries cannot see missing headwords); ahead of the reader, the stubs `anticipar` (six DLE senses, two disused) and `irradiar` were filled, and `anticiparse` got the DLE's "adelantarse a otra persona" sense. All are Codex-reconciled, cited to the DLE, and patched or added locally (aliases `latientes`, `marronácea`, `marronáceos`, `marronáceas`). On 2026-12-21, from screenshots, `componente` got the general sense it lacked (adjective "que forma parte de un todo o de un grupo", also used as a noun, plus the masculine noun for a part of something; its uncited physics sense, which defined a vector component as the force's magnitude and listed it as masculine, was removed the same day), and the stubs `hormiguear` and `empaquetar` (six senses, in the current DLE's order) were filled; ahead of the reader, the stub `retumbar` was filled and `reojo` was created (`{{impropia}}`, used only in *de reojo*, linking `mirar de reojo`). All are Codex-reconciled, cited to the DLE, and patched or added locally. `bajá` needed no change (its noun entry exists, but the build also maps it to `bajar` as a vos imperative, so the panel opens on the verb), and `agotándolo` is the attached-pronoun limitation. On 2026-12-22, from screenshots, the stubs `enfundar`, `entonar` (seven senses), `entonarse` (three) and `saldar` (three) were filled, `fanfarronada` and `pececillo` were created, and `saldo` got the DLE's "final result" sense; ahead of the reader, the stub `encabezar` (seven senses) was filled. `enumerar` (ahead of the reader), `jarretar` and `chozar` (the empty verbs the panel opens on for `jarrete` and `choza`; `chozar` is cited to Alemany 1917, as the DLE lacks it) are patched locally and wait for 2026-12-23 on Wikcionario, under a cap of eight pages a day. All are Codex-reconciled, and patched or added locally (aliases `fanfarronadas`, `pececillos`). The corrected `componente` was also copied to the device that day. On 2026-12-23 those three were published (`enumerar`, `jarretar`, `chozar`); from screenshots, `narizota` (cited to the DLE's `narizotas`) and `ratonil` were created; ahead of the reader, `precario` got the adjective section it lacked (three DLE senses; its general sense had been filed under the noun, and without `{{es.adj}}` `precaria` found nothing) and the stub `inutilizar` was filled. All are Codex-reconciled, and patched or added locally (aliases `narizotas`, `ratoniles`, `precaria`, `precarias`). On 2026-12-24, ahead of the reader, the stub `detectar` was filled (its second sense now marked telecommunications, as in the DLE, instead of electricity and electronics) and `hilillo` was created (a diminutive of `hilo`; the DLE has no entry for it, so it is cited to `-illo` and `hilo`). The stubs `masacrar` and `metalizar`, the missing `confortablemente`, and `metalizado` (until then only a participle page; its "shines like metal" sense is cited to Espasa-Calpe 2005, as the DLE has only the money-minded one) were published the same day and patched or added locally. `aplazamiento` already had a page newer than the installed snapshot, so it was only added locally. All are Codex-reconciled except `aplazamiento`, copied as it stands (aliases `hilillos`, `aplazamientos`, `metalizada`, `metalizados`, `metalizadas`). On 2026-12-25 `infundir` (its heat sense, as in the sun's rays, is in no dictionary checked, so it was not added), `negarse`, `librar`, `condenar`, `instalar`, `mostrarse`, `encogerse` (with `encogerse de hombros`) and `dividido` were published, Codex-reconciled; their local patches went on the device on 2026-12-26. On 2026-12-26, from screenshots, `ebullición` got plainer definitions and `apodar` its current sense first (the two obsolete ones had come before it); ahead of the reader, `viajante` and `detenidamente` were created, the stub `maniobrar` was filled, `constitución` got its physical sense and `expensas` the phrase `a expensas de`. All are Codex-reconciled, published, and patched or added locally (alias `viajantes`, whose form page now links to `viajante`). The reader.dict metadata identifies a 2026 release and a copyright notice. Dictionary data and generated search indexes are not included in this repository; their redistribution terms have not been reviewed.

The dictionary-specific `es-es.css` matched its available backup copy and is not included. The BOOX `.onyxdict/onyxdict.css` originally matched its backup; the reader.dict font override above was subsequently appended to it.

### Third dictionary: KOReader Dicts Spanish

Installed release `v1.2.0` from
[DanielGregorini/koreader-dicts](https://github.com/DanielGregorini/koreader-dicts/releases/tag/v1.2.0)
in `dicts/koreader-dicts-es-es/`. Its display name was changed from `es-es` to
`Español - KOReader Dicts` for easier identification in BOOX's dictionary list.
The archive includes its CC BY-SA 4.0 licence and attribution files; both were
preserved. It draws from Wiktionary, so content overlaps with the other editions.

The installed data contains 133,146 entries and 1,003,665 synonym/inflection
index records. All definition offsets and synonym targets were checked, and
copied files were read back and compared by SHA-256. Sample definitions for
`casa`, `leer`, and `libro` were checked. App recognition and appearance still
require checking on the device: reopen Dictionary and scan/select the new
entry in dictionary settings if necessary.

## EPUB word joiners and dictionary lookup

Spanish EPUBs often glue a dialogue dash to the neighbouring word with an invisible U+2060 WORD JOINER (`malhumor&#x2060;—`). When a selection in NeoReader reaches the word's last letter, the joiner goes into the dictionary query and no definition panel opens; selecting all but the last letter opens the panel but looks up the wrong string. Confirmed on 2026-12-14 (firmware 4.3.1) by removing the joiner after `malhumor` and `contertulio` in *El refugio*: both then opened the panel. Reported to BOOX through the device's Feedback form the same day.

Until NeoReader strips these characters itself, run [`tools/epub_strip_invisible.py`](tools/epub_strip_invisible.py) on every EPUB copied to the device. It removes U+2060, U+200B and U+FEFF from the book's (X)HTML and leaves everything else byte-for-byte the same; books with nothing to remove are left untouched:

```sh
python3 tools/epub_strip_invisible.py \
  "/run/user/1000/gvfs/mtp:host=…/Almacenamiento interno compartido/Books/"*.epub
```

On 2026-12-14 it removed 10,619 characters from the six books then on the device (1,117 to 3,286 each); the originals stay in `~/Documents/libros/`, so no other backup is kept (`--backup DIR` makes one if a book is not there).

## Fonts

The source device has these files in its internal-storage `fonts/` folder:

- `Bookerly-Regular.ttf`
- `Bookerly-Italic.ttf`
- `Bookerly-Bold.ttf`
- `Bookerly-BoldItalic.ttf`

Font binaries are not included, and this repository does not grant permission to redistribute them. If you have appropriately licensed copies, place them in `fonts/` and select the font in the reader's font menu. Font selection and other app preferences are not exported here.

## Scope and verification

The original 13px Wikcionario snippet was checked against both installed app stylesheets and the reader's saved pre-customization backup. The subsequent 15px revision was installed in both app stylesheets and `.onyxdict/onyxdict.css`, with backups and read-back verification; its appearance still needs checking after reopening the apps. This confirms the extracted additions; it is not a visual test or a compatibility test on another device. No personal reading history, annotations, books, account settings, complete Android folders, or backup files are included.

Firmware and app versions were not captured. When reporting compatibility, include your model, firmware, app version, and a dictionary entry that demonstrates the behavior, without personal information.
