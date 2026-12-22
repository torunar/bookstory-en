# BookStory - English Translation

![BOOKSTORY](img.png)

*BookStory* is a book store business simulator from KairoSoft. Released as freeware, it has only been available in Japanese until now. 

[Original thread with some more context plus behind the scenes hex editing action!](https://mobile.twitter.com/unrealchill/status/1375828018711650305)

**WINDOWS PLAYABLE ALPHA [HERE](https://github.com/xraymemory/bookstory-en/releases/download/0.5/BookStory.zip)**

**MENUS AND UI ELEMENTS ARE 99% TRANSLATED! WE ARE LIVE**


Translated source files and playable binaries are in the `en` directory. To change the English text in the game, edit one of these files and run `python3 patch_strings.py`:

* `translation_strings.csv`: text in the game's code (messages, books, staff, news). Any length works.
* `translation_forms.csv`: labels in the game's windows. The English can't take more bytes than the Japanese (Shift-JIS).

The same script applies `layout_patches.csv` (window and label sizes) and `code_patches.csv` (changes to the game's code).

## IMPROVEMENTS
**Translation**
* Translated the remaining text: messages, status bar, menus, window titles, book and magazine names and descriptions, staff, customer comments and news articles.
* English text can now be longer than the Japanese original.

**Numbers, prices and dates**
* Amounts of money and book counts have thousands separators: `1,234,567¥`.
* Prices use the yen symbol: `¥` in windows, and the wider `￥` in the status bar and message boxes. The main window's title bar uses `yen`.
* Dates are shown as `2026-12-22` instead of `2026 Y 12 M 22 D`.

**Windows and layout**
* The magazine and book selection windows and the inventory windows are wider, so long names fit on one line.
* The main window starts at 960 x 680 pixels, and the store window always opens at full size, without scrollbars, also after expanding the store.
* The title picture is in the middle of the main window when the game starts.
* Book and magazine descriptions are aligned to the left.
* Labels in the status window line up in two straight columns.
* "Top Books" and "Top Mags" no longer overlap the icons in the Book Biz News window.
* The news article windows are bigger, so whole articles fit.

**Fixes**
* Fixed a random "Run-time error '13': Type mismatch" after loading a saved game. The Visual Basic runtime sometimes loaded empty fields as an invisible character. The game now clears those values as it loads them.
* Added `BookStory_en.exe.manifest`, which asks Windows 11 to run the game with the Japanese code page, so any Japanese text isn't shown as `???`.

## Current translations
* English (playable)
* German (not playable yet)
* Romanian (not playable yet)

## INSTALLATION HELP
You should be able to run `BookStory_en.exe` directly. I've tested it out on Windows 95, 2000, and 10. 

If you receive a message like "The program can't start because MSVBVM50.DLL is missing from your computer. Try reinstalling the program to fix this problem." the fix is to install the VB6.0 Runtime Plus https://sourceforge.net/projects/vb6extendedruntime/

## JAPANESE TEXT SHOWS AS ???
The game is not a Unicode program. Untranslated text turns into `?` when Windows uses a non-Japanese code page, whatever font is installed.

* **Windows 11:** keep `BookStory_en.exe.manifest` in the same folder as `BookStory_en.exe`. It asks Windows to run the game with the Japanese code page (932).
* **Windows 10 and older:** the manifest's `ja-JP` setting is not supported. If the game does not start, delete the manifest. Set "Language for non-Unicode programs" to Japanese (Japan) in the Region settings and restart.
* **Wine:** keep the manifest next to the .exe. Tested with a current GE-Proton build: the window title is `????` without the manifest and Japanese with it. The game also needs `MSVBVM50.DLL`, `COMDLG32.OCX` and `COMCTL32.OCX`. It hung at startup on GE-Proton 9-6.
  If text shows as small boxes, Wine has no Japanese font: link one (e.g. Noto Sans CJK JP) to `Tahoma` and `MS Sans Serif` under `HKLM\Software\Microsoft\Windows NT\CurrentVersion\FontLink\SystemLink`.

## RUNNING ON MAC
According to joelburget on HN, the following snippet lets you play BookStory on OSX via `wine`

``` brew tap gcenx/wine brew install --cask --no-quarantine wine-crossover brew install winetricks winetricks corefonts vcrun6 vb5run native_oleaut32 vcrun2010 richtx32 comdlg32 comctl32ocx wine BookStory_en.exe ```

## DEVELOPER-DISCORD
If you have trouble getting things running or just want to follow the newest developments, you may join our Discord server: https://discord.gg/XqAhyqyUxU

## TO DO
* Test `BookStory_en.exe.manifest` on Windows 11 (see "Japanese text shows as ???") and check that it doesn't stop the game from starting on Windows 10.
* Play through the game and check that the translated text fits its windows and reads well.
