# Independent C2 verification evidence

All 28 Git blobs are original binary fragments, not Base64 text. Reconstruct in lexical filename order from this directory:

```sh
cat evidence/C2_evidence.part* > WRONG_TRACK_C2_INDEPENDENT_VERIFICATION.zip
sha256sum WRONG_TRACK_C2_INDEPENDENT_VERIFICATION.zip
unzip -t WRONG_TRACK_C2_INDEPENDENT_VERIFICATION.zip
unzip WRONG_TRACK_C2_INDEPENDENT_VERIFICATION.zip -d c2-evidence
(cd c2-evidence && sha256sum -c SHA256SUMS.txt)
```

Expected size 34519209 bytes, SHA256 bb0bae2ad959916e8cf2368754cc6c75643f258db0655b35ac7123489da2e49e. 715 manifest entries. Full identical Drive archive: https://drive.google.com/file/d/1eDa-gPgOAV8DdOikBrmO1zMcdVetXdDw/view . README/REPORT and REPRODUCE inside ZIP. No game changes. Local SHA1 Git object identities:

f7301beb732e747480e5876a98a81e7b606625f9  evidence/C2_evidence.part00.00
cf611775d9f9616dc5d18e0b2972f92444d21558  evidence/C2_evidence.part00.01
7c289297b434fa26488fcff29bc0865c4ab0ff3f  evidence/C2_evidence.part00.02
266a7227ce4e2e6f0e2510fa3a0396cfc377b570  evidence/C2_evidence.part00.03
8e98e07955f2164e641352f4b108ac5db4ab0f43  evidence/C2_evidence.part01.00
792e5ee27038b1d1742493a80d087afc0662048a  evidence/C2_evidence.part01.01
04dab922e6d0e73b2e73564970174cf62a4d198f  evidence/C2_evidence.part01.02
21935a17f8c36c8a1acf26edea07843f085b3e62  evidence/C2_evidence.part01.03
c151e5fb57324bc25731d9c5aa84b62e4497b6a7  evidence/C2_evidence.part02.00
721ce4622dd90684fc11447d4e71575e4c2a402d  evidence/C2_evidence.part02.01
8aa88ea10c00cb96a13cd699fefe85aae098297c  evidence/C2_evidence.part02.02
62de679e28de47972b3b0918f6e91aae135ed112  evidence/C2_evidence.part02.03
0f6bec426add427b8b6394f90842005128160e9f  evidence/C2_evidence.part03.00
4f38a0b1dec9d19171ca69aa0051638e01ff43f6  evidence/C2_evidence.part03.01
c523a9a6d27fdde93b1007d1d433b45af948a228  evidence/C2_evidence.part03.02
935de6d61cb713524d41277c8f7d23d601159fc7  evidence/C2_evidence.part03.03
c777a34ff85d90feb5e624b97dce2e0a3398408d  evidence/C2_evidence.part04.00
5ae412710d5f1d40a3682c05cab061e89f0cc609  evidence/C2_evidence.part04.01
ad32b16f1c5c5e5d09b2c47d9769180d8cc5d484  evidence/C2_evidence.part04.02
86b22587a98c6bd5ced1342f76f9b51367a937f9  evidence/C2_evidence.part04.03
05ebdc6dc33193bbb4d62f8de86613dac6201379  evidence/C2_evidence.part05.00
a5b4ab7536ad3705fb9cdcc6ce5a9993c7698673  evidence/C2_evidence.part05.01
46d393c982b71c6a9e6cc6be07f84f4f46c988e4  evidence/C2_evidence.part05.02
fead4350bf13e35bdf477e70dca9348536da3493  evidence/C2_evidence.part05.03
0314a9fa666049b743f20a4d2579f522887c7aa4  evidence/C2_evidence.part06.00
d0923221aaab4115c5833f08449b52986348d82d  evidence/C2_evidence.part06.01
d82153e8e49a80a29f131b439d6116cadcb99bd8  evidence/C2_evidence.part06.02
a62e3312eeaa7b22b99cd2220472d640f4b25111  evidence/C2_evidence.part06.03
