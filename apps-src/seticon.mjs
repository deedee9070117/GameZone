// Puts the GameZone icon and name into GameZone.exe (what rcedit would do, without needing wine).
import * as ResEdit from "resedit"; import * as PE from "pe-library"; import fs from "fs";
const file = "dist/win-unpacked/GameZone.exe";
const exe = PE.NtExecutable.from(fs.readFileSync(file), { ignoreCert: true });
const res = PE.NtExecutableResource.from(exe);
const ico = ResEdit.Data.IconFile.from(fs.readFileSync("build/icon.ico"));
const groups = ResEdit.Resource.IconGroupEntry.fromEntries(res.entries);
ResEdit.Resource.IconGroupEntry.replaceIconsForResource(res.entries, groups.length ? groups[0].id : 1, groups.length ? groups[0].lang : 1033, ico.icons.map(i => i.data));
const vi = ResEdit.Resource.VersionInfo.fromEntries(res.entries)[0];
vi.setStringValues({ lang: 1033, codepage: 1200 }, { FileDescription: "GameZone", ProductName: "GameZone", CompanyName: "GameZone", OriginalFilename: "GameZone.exe", InternalName: "GameZone", LegalCopyright: "GameZone" });
vi.setFileVersion(1, 0, 0, 0, 1033); vi.setProductVersion(1, 0, 0, 0, 1033); vi.outputToResourceEntries(res.entries);
res.outputResource(exe); fs.writeFileSync(file, Buffer.from(exe.generate())); console.log("icon set");
