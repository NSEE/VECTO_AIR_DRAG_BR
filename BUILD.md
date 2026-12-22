VECTO_Air_Drag_BR: Development
==============================

### REQUIREMENTS
  * Visual Studio 2022 (with the .NET desktop development workload, for VB.NET)
  * .NET Framework 4.8 developer pack
  * Access to the NuGet packages `Newtonsoft.Json`, `Newtonsoft.Json.Schema` and `VectoHashing`

`VectoHashing` (with `VectoCommon`) is published in the _vecto nuget registry_ of the
European Commission. If the restore does not find it, add the registry:

```sh
dotnet nuget add source "https://code.europa.eu/api/v4/projects/89/packages/nuget/index.json" --name "gitlab-registry" --username <USERNAME> --password <PERSONAL_ACCESS_TOKEN>
```

or for more details follow the [Vecto Wiki](https://code.europa.eu/vecto/vectoci/-/wikis/VECTO-CI/setup#vecto-users-setup).

### VERSION
The version is defined only in `Directory.Build.props`:

  * `AirDragBrVersion`: version of VECTO_Air_Drag_BR (e.g. `1.0`). Used for the window
    titles, the log, the output files, the job files, the `AppVersion` of the XML for VECTO,
    the product name of `AirDrag.exe` and the names of the release folder and zip.
  * `Version`: European VECTO Air Drag version this build is based on (e.g. `3.3.5`).
    Shown for traceability (About dialog, log, output files) and used as the file version
    of `AirDrag.exe`.

### BUILD
Build the solution `AirDrag.sln` in the configuration **Release | x86**:

  * Visual Studio 2022: open `AirDrag.sln`, select `Release` and `x86`,
    then Build > Rebuild Solution.
  * Command line (PowerShell, in the repository folder):

```powershell
& "C:\Program Files\Microsoft Visual Studio\2022\Community\MSBuild\Current\Bin\MSBuild.exe" AirDrag.sln /restore /p:Configuration=Release /p:Platform=x86 /v:m
```

Notes:
  * Use MSBuild (Visual Studio). `dotnet build` fails on the resources of the project.
  * Close `AirDrag.exe` before building, otherwise the executable is locked.
  * The **Debug** configuration creates no release package, and it keeps the criteria
    editable in declaration mode. Use it only for development.

### OUTPUT
The Release build runs the target `Packaging` (`Directory.Build.targets`), which deletes
and recreates the folders `Deploy` and `Package` (both ignored by git):

  * `CSE\bin\Release\AirDrag.exe`: the executable.
  * `Deploy\YYYY_MM_DD-VECTO_Air_Drag_BR_<version>\`: the release folder with
    `AirDrag.exe` and its DLLs, `DemoData\`, `Docs\` (PDF files only), `README.md`,
    `CHANGES.md`, `BUILD.md` and `COPYING.txt`.
  * `Package\YYYY_MM_DD-VECTO_Air_Drag_BR_<version>.zip`: the zip of the release folder,
    to be distributed.

`YYYY_MM_DD` is the date of the build.

### RELEASE
1. Set the new version in `Directory.Build.props` (`AirDragBrVersion`).
2. Update `CHANGES.md` with the changes since the last release and the release date.
3. Update the release notes PDF: run `Docs/convert_release_notes.py` (or
   `Docs/convert_release_notes.ps1` if pandoc and weasyprint are installed).
4. Update the user manual if needed (`Docs/VECTO_AirDrag_UserManual_BR_<version>.docx`),
   export it to PDF and remove the files of the previous version (every PDF in `Docs`
   goes into the package). The file names must keep `VECTO_AirDrag_UserManual` and
   `VECTO_AirDrag_ReleaseNotes`: the menu Help and the welcome window search for them.
5. Build in Release | x86 (see above).
6. Test the package: unzip it into a new folder, start `AirDrag.exe`, check the version in
   the window title and in the About dialog and evaluate the `DemoData`.
7. Commit, push and create a tag and a GitHub release with the zip from `Package\`.
