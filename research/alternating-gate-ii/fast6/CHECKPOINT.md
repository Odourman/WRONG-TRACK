# FAST6 qualification candidate (not promoted)

ROM NTSC F6, 16,384 bytes; SHA-256 eac5a586c3c639fcf30c255533a4cb60cf41e761f496935882045aac6f834cf3. Apply CP1-to-fast6.patch with `patch -p1` inside a copy of the complete CP1 source directory (e68a6f328d2d8636318ff251461b4ef993275b2f, research/alternating-gate-ii/cp1) and run its build.sh with the approved DASM. Both ROM identities were checked again after reconstruction.

CP2/FAST5 repaired the raster faults but was rejected for changed freight positioning in specific frames. FAST6 restores the shared early gateway/sort timing; the only early saving is a first mark into the already-zeroed bucket arrays. The exact four 25,000-frame Stella pixel traces matched CP1 during initial qualification. After the cloud executor recycled, both builds matched again and native tests were restarted so the final report can carry retrievable raw evidence. Do not treat this checkpoint as released or as a completed stress-test claim.
