# Kernel + Platform source — Samsung Galaxy F22 (SM-E225F)

Extracted from **Samsung Mobile Open Source** `SM-E225F_SWA_13_Opensource.zip`
(Android 13 / `SWA`, `f22`, MediaTek `mt6768`, Linux **4.14.186**).

- `kernel/` full Linux 4.14.186 source. `f22_defconfig` + `f22_00_defconfig`,
  `mt6768-general_variant`. NOT Lineage `mt6768-unifiedk414_lineage_defconfig`.
- `platform/` Samsung Android-13 **platform modules** (art, system, external,
  frameworks, libcore, vendor + `build_64bit.sh`) to overlay onto AOSP. NOT a
  complete Android platform tree. Full import: **13,981 files**, commit
  `125142eb` (`git ls-tree -r origin/main --name-only | grep -c '^platform/'`).
- `README_Kernel.txt`, `README_Platform.txt` original Samsung instructions
  (GCC aarch64-linux-android-4.9 + clang-r383902, `f22_defconfig`, Android 13).

Re-published from Samsung opensource. Kernel GPLv2; platform modules retain
upstream licenses. **No proprietary vendor blobs.** Original tarballs are in
`SM-E225F_SWA_13_Opensource.zip` (not re-uploaded).

For Android 17 RisingOS prefer
`samsung-mt6768-aosp/android_kernel_samsung_mt6768@lineage-24.0`
(**4.14.357-openela**, `mt6768-unifiedk414_lineage_defconfig` + `f22.config`,
clang `r416183b`) — newer + Lineage-patched, **not identical** to stock 4.14.186.
